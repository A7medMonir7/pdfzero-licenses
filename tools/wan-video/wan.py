#!/usr/bin/env python3
"""
AI image + video tool: ImagineArt, Alibaba Wan (DashScope) or Magic Hour.

Generate stills and walkthrough clips, then join the clips into one video.
Pick the service with --provider imagine|wan|magichour (default: env VIDEO_PROVIDER, else wan).

Commands:
  t2i    text -> image            (ImagineArt only)
  i2i    reference image(s) + prompt -> image (ImagineArt only)
  models list ImagineArt models and their inputs
  t2v    text -> video
  i2v    one image + prompt -> video
  kf2v   first frame + last frame + prompt -> video (camera move between two shots)
  shots  run a whole list of shots from a JSON file, then join them
  join   join existing mp4 clips into one (needs ffmpeg)
  status check a task id

ImagineArt key: env IMAGINE_API_KEY. Defaults: seedream-5.5 (images), seedance-2.0-fast-frames
(video); any model from `models` works with --model, extra inputs with --input key=value.
Images can be a public URL or a local file (Wan: sent as base64; Magic Hour: uploaded first).
Magic Hour key: env MAGIC_HOUR_API_KEY. Default model ltx-2.5 at 480p (works on the free plan);
use --model / --resolution for better ones (e.g. kling-3.0, seedance-2.5, 1080p).
Wan key: env DASHSCOPE_API_KEY (in the Claude cloud session the proxy injects it,
so any placeholder works). Region: env DASHSCOPE_BASE_URL
(default https://dashscope-intl.aliyuncs.com; mainland China: https://dashscope.aliyuncs.com).
"""
import imagine
import argparse, base64, json, mimetypes, os, shutil, ssl, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

BASE = os.environ.get("DASHSCOPE_BASE_URL", "https://dashscope-intl.aliyuncs.com").rstrip("/")
KEY = os.environ.get("DASHSCOPE_API_KEY", "proxy-injected")
MH_BASE = "https://api.magichour.ai"
MH_KEY = os.environ.get("MAGIC_HOUR_API_KEY", "proxy-injected")
MH_DEFAULT_MODEL = "ltx-2.5"
MH_DEFAULT_RES = "480p"

DEFAULT_MODELS = {"t2v": "wan2.2-t2v-plus", "i2v": "wan2.2-i2v-plus", "kf2v": "wan2.1-kf2v-plus"}
ENDPOINTS = {
    "t2v": "/api/v1/services/aigc/video-generation/video-synthesis",
    "i2v": "/api/v1/services/aigc/video-generation/video-synthesis",
    "kf2v": "/api/v1/services/aigc/image2video/video-synthesis",
}


def _ctx():
    ca = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")
    if not ca and os.path.exists("/root/.ccr/ca-bundle.crt"):
        ca = "/root/.ccr/ca-bundle.crt"
    return ssl.create_default_context(cafile=ca) if ca else ssl.create_default_context()


def _req(method, path_or_url, body=None, headers=None, key=None):
    url = path_or_url if path_or_url.startswith("http") else BASE + path_or_url
    h = {"Authorization": f"Bearer {key or KEY}", "Content-Type": "application/json"}
    h.update(headers or {})
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, context=_ctx(), timeout=120) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code} from {url}: {e.read().decode(errors='replace')}")


def image_ref(src):
    """Public URL as-is; local file -> base64 data URI."""
    if src.startswith(("http://", "https://", "oss://", "data:")):
        return src
    mime = mimetypes.guess_type(src)[0] or "image/png"
    with open(src, "rb") as f:
        return f"data:{mime};base64,{base64.b64encode(f.read()).decode()}"


def build(kind, prompt, model=None, image=None, first=None, last=None,
          resolution=None, size=None, duration=None, negative=None, seed=None):
    inp = {"prompt": prompt}
    params = {"prompt_extend": True}
    if negative:
        inp["negative_prompt"] = negative
    if kind == "t2v":
        params["size"] = size or "1920*1080"
    elif kind == "i2v":
        inp["img_url"] = image_ref(image)
        params["resolution"] = resolution or "1080P"
    elif kind == "kf2v":
        inp["first_frame_url"] = image_ref(first)
        inp["last_frame_url"] = image_ref(last)
        params["resolution"] = resolution or "720P"
    if duration:
        params["duration"] = int(duration)
    if seed is not None:
        params["seed"] = int(seed)
    return {"model": model or DEFAULT_MODELS[kind], "input": inp, "parameters": params}


def submit(kind, payload):
    r = _req("POST", ENDPOINTS[kind], payload, {"X-DashScope-Async": "enable"})
    tid = r.get("output", {}).get("task_id")
    if not tid:
        sys.exit(f"No task id returned: {json.dumps(r, ensure_ascii=False)}")
    print(f"task {tid} submitted ({payload['model']})", flush=True)
    return tid


def wait(tid, every=15, timeout=1800):
    start = time.time()
    while True:
        r = _req("GET", f"/api/v1/tasks/{tid}")
        out = r.get("output", {})
        st = out.get("task_status")
        print(f"  [{int(time.time() - start)}s] {st}", flush=True)
        if st == "SUCCEEDED":
            return out.get("video_url")
        if st in ("FAILED", "CANCELED", "UNKNOWN"):
            sys.exit(f"Task {tid} {st}: {json.dumps(out, ensure_ascii=False)}")
        if time.time() - start > timeout:
            sys.exit(f"Timed out waiting for {tid}")
        time.sleep(every)


def download(url, dest):
    os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)
    with urllib.request.urlopen(url, context=_ctx(), timeout=300) as r, open(dest, "wb") as f:
        shutil.copyfileobj(r, f)
    print(f"saved {dest}", flush=True)
    return dest


# ---------------- Magic Hour ----------------

def mh(method, path, body=None):
    return _req(method, MH_BASE + path, body, key=MH_KEY)


def mh_upload(src):
    """Public URL or already-uploaded path as-is; local file -> upload, return file_path."""
    if src.startswith(("http://", "https://", "api-assets/", "saved-items/")):
        return src
    ext = os.path.splitext(src)[1].lstrip(".").lower() or "png"
    item = mh("POST", "/v1/files/upload-urls", {"items": [{"type": "image", "extension": ext}]})["items"][0]
    with open(src, "rb") as f:
        data = f.read()
    req = urllib.request.Request(item["upload_url"], data=data, method="PUT")
    try:
        urllib.request.urlopen(req, context=_ctx(), timeout=300).close()
    except urllib.error.HTTPError as e:
        sys.exit(f"Upload failed HTTP {e.code}: {e.read().decode(errors='replace')[:300]}")
    except urllib.error.URLError as e:
        host = urllib.parse.urlsplit(item["upload_url"]).hostname
        sys.exit(f"Upload to {host} failed ({e.reason}). If the network blocks that host, allow it.")
    print(f"uploaded {os.path.basename(src)} -> {item['file_path']}", flush=True)
    return item["file_path"]


def mh_run(kind, out, prompt, model=None, image=None, first=None, last=None, resolution=None,
           duration=None, size=None, orientation=None, negative=None, seed=None, name=None):
    body = {"end_seconds": float(duration or 5), "style": {"prompt": prompt},
            "model": model or MH_DEFAULT_MODEL, "resolution": (resolution or MH_DEFAULT_RES).lower()}
    if name:
        body["name"] = name
    if kind == "t2v":
        if orientation:
            body["orientation"] = orientation
        elif size:
            w, h = (int(x) for x in size.replace("x", "*").split("*"))
            body["orientation"] = "portrait" if h > w else "square" if h == w else "landscape"
        path = "/v1/text-to-video"
    else:
        assets = {"image_file_path": mh_upload(image or first)}
        if kind == "kf2v":
            assets["end_image_file_path"] = mh_upload(last)
        body["assets"] = assets
        path = "/v1/image-to-video"
    r = mh("POST", path, body)
    pid = r["id"]
    print(f"project {pid} submitted ({body['model']}, {body['resolution']}, "
          f"~{r.get('credits_charged', '?')} credits)", flush=True)
    url = mh_wait(pid)
    return download(url, out)


def mh_wait(pid, every=10, timeout=1800):
    start = time.time()
    while True:
        r = mh("GET", f"/v1/video-projects/{pid}")
        st = r.get("status")
        print(f"  [{int(time.time() - start)}s] {st}", flush=True)
        if st == "complete":
            d = r.get("downloads") or ([r["download"]] if r.get("download") else [])
            if not d:
                sys.exit(f"Project {pid} complete but has no download URL")
            return d[0]["url"]
        if st in ("error", "canceled"):
            sys.exit(f"Project {pid} {st}: {json.dumps(r.get('error'), ensure_ascii=False)}")
        if time.time() - start > timeout:
            sys.exit(f"Timed out waiting for {pid}")
        time.sleep(every)


IMAGINE_ONLY = ("aspect", "extra", "audio", "images")


def run(kind, out, provider=None, **kw):
    provider = (provider or os.environ.get("VIDEO_PROVIDER") or "wan").lower()
    if provider in ("imagine", "imagineart"):
        return imagine.run(kind, out, download, **kw)
    if kind in ("t2i", "i2i"):
        sys.exit("Image generation (t2i/i2i) is only available with --provider imagine")
    for k in IMAGINE_ONLY:
        kw.pop(k, None)
    if provider in ("magichour", "magic-hour", "mh"):
        return mh_run(kind, out, **kw)
    kw.pop("orientation", None); kw.pop("name", None)
    url = wait(submit(kind, build(kind, **kw)))
    return download(url, out)


def join(clips, out, fps=30, width=1920, height=1080):
    """Normalise every clip to the same size/fps and concatenate (no audio)."""
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg not found")
    args = ["ffmpeg", "-v", "error", "-y"]
    for c in clips:
        args += ["-i", c]
    vf = "".join(
        f"[{i}:v]scale={width}:{height}:force_original_aspect_ratio=increase,"
        f"crop={width}:{height},fps={fps},setsar=1[v{i}];" for i in range(len(clips)))
    vf += "".join(f"[v{i}]" for i in range(len(clips))) + f"concat=n={len(clips)}:v=1:a=0[out]"
    args += ["-filter_complex", vf, "-map", "[out]", "-c:v", "libx264", "-pix_fmt", "yuv420p",
             "-crf", "18", "-movflags", "+faststart", out]
    subprocess.run(args, check=True)
    print(f"joined -> {out}")


def cmd_shots(a):
    with open(a.file, encoding="utf-8") as f:
        spec = json.load(f)
    base_dir = os.path.dirname(os.path.abspath(a.file))
    outdir = os.path.join(base_dir, spec.get("out_dir", "out"))
    defaults = spec.get("defaults", {})
    clips = []
    for i, shot in enumerate(spec["shots"], 1):
        s = {**defaults, **shot}
        name = s.pop("name", f"shot{i:02d}")
        if s.get("provider") == "magichour":
            s["name"] = name
        kind = s.pop("type")
        local = lambda v: v if v.startswith(("http", "data:", "oss://")) else os.path.join(base_dir, v)
        for k in ("image", "first", "last"):
            if k in s:
                s[k] = local(s[k])
        if "images" in s:
            s["images"] = [local(v) for v in s["images"]]
        if isinstance(s.get("input"), dict):  # {"input": {"generate_audio": true}} -> --input pairs
            s["extra"] = [f"{k}={json.dumps(v)}" for k, v in s.pop("input").items()]
        is_image = kind in ("t2i", "i2i")
        dest = os.path.join(outdir, f"{i:02d}_{name}.{'png' if is_image else 'mp4'}")
        if os.path.exists(dest) and not a.force:
            print(f"skip {dest} (exists, use --force to redo)")
        else:
            print(f"\n== {i}/{len(spec['shots'])} {name} ({kind})")
            run(kind, dest, **s)
        if not is_image:
            clips.append(dest)
    if not a.no_join and len(clips) > 1:
        join(clips, os.path.join(outdir, spec.get("final", "walkthrough.mp4")))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)

    def common(x):
        x.add_argument("--prompt", required=True)
        x.add_argument("--out", required=True)
        x.add_argument("--model")
        x.add_argument("--duration", type=int, help="seconds, if the model supports it")
        x.add_argument("--negative")
        x.add_argument("--seed", type=int)
        x.add_argument("--provider", choices=["imagine", "wan", "magichour"], help="default: env VIDEO_PROVIDER or wan")
        x.add_argument("--aspect", help="aspect ratio, e.g. 16:9 or 9:16 (ImagineArt)")
        x.add_argument("--input", dest="extra", action="append", metavar="KEY=VALUE",
                       help="extra model input, repeatable (ImagineArt), e.g. --input generate_audio=true")

    ti = sp.add_parser("t2i"); common(ti); ti.add_argument("--resolution", help="e.g. 1K, 2K")
    ii = sp.add_parser("i2i"); common(ii); ii.add_argument("--image", dest="images", action="append", required=True,
                                                         help="reference image, repeatable"); ii.add_argument("--resolution")
    mo = sp.add_parser("models"); mo.add_argument("--type", choices=["image", "video"])
    t = sp.add_parser("t2v"); common(t); t.add_argument("--size", help="e.g. 1920*1080 or 1080*1920"); t.add_argument("--orientation", choices=["landscape", "portrait", "square"])
    i = sp.add_parser("i2v"); common(i); i.add_argument("--image", required=True); i.add_argument("--resolution")
    k = sp.add_parser("kf2v"); common(k); k.add_argument("--first", required=True); k.add_argument("--last", required=True); k.add_argument("--resolution")
    s = sp.add_parser("shots"); s.add_argument("file"); s.add_argument("--force", action="store_true"); s.add_argument("--no-join", action="store_true")
    j = sp.add_parser("join"); j.add_argument("clips", nargs="+"); j.add_argument("--out", required=True)
    st = sp.add_parser("status"); st.add_argument("task_id"); st.add_argument("--provider", choices=["imagine", "wan", "magichour"])
    a = p.parse_args()

    if a.cmd == "models":
        imagine.list_models(a.type)
    elif a.cmd in ("t2i", "i2i", "t2v", "i2v", "kf2v"):
        kw = {k: v for k, v in vars(a).items() if k not in ("cmd", "out") and v is not None}
        run(a.cmd, a.out, **kw)
    elif a.cmd == "shots":
        cmd_shots(a)
    elif a.cmd == "join":
        join(a.clips, a.out)
    elif a.cmd == "status":
        prov = (a.provider or os.environ.get("VIDEO_PROVIDER") or "wan").lower()
        if prov in ("imagine", "imagineart"):
            r = imagine.status(a.task_id)
        elif prov == "magichour":
            r = mh("GET", f"/v1/video-projects/{a.task_id}")
        else:
            r = _req("GET", f"/api/v1/tasks/{a.task_id}")
        print(json.dumps(r, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
