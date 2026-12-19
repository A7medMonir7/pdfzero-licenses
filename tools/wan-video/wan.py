#!/usr/bin/env python3
"""
Wan video tool (Alibaba Cloud Model Studio / DashScope).

Generate walkthrough clips with Alibaba's Wan models, then join them into one video.

Commands:
  t2v    text -> video
  i2v    one image + prompt -> video
  kf2v   first frame + last frame + prompt -> video (camera move between two shots)
  shots  run a whole list of shots from a JSON file, then join them
  join   join existing mp4 clips into one (needs ffmpeg)
  status check a task id

Images can be a public URL or a local file (sent as base64).
API key: env DASHSCOPE_API_KEY (in the Claude cloud session the proxy injects it,
so any placeholder works). Region: env DASHSCOPE_BASE_URL
(default https://dashscope-intl.aliyuncs.com; mainland China: https://dashscope.aliyuncs.com).
"""
import argparse, base64, json, mimetypes, os, shutil, ssl, subprocess, sys, time, urllib.error, urllib.request

BASE = os.environ.get("DASHSCOPE_BASE_URL", "https://dashscope-intl.aliyuncs.com").rstrip("/")
KEY = os.environ.get("DASHSCOPE_API_KEY", "proxy-injected")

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


def _req(method, path_or_url, body=None, headers=None):
    url = path_or_url if path_or_url.startswith("http") else BASE + path_or_url
    h = {"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"}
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


def run(kind, out, **kw):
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
        kind = s.pop("type")
        for k in ("image", "first", "last"):
            if k in s and not s[k].startswith(("http", "data:", "oss://")):
                s[k] = os.path.join(base_dir, s[k])
        dest = os.path.join(outdir, f"{i:02d}_{name}.mp4")
        if os.path.exists(dest) and not a.force:
            print(f"skip {dest} (exists, use --force to redo)")
        else:
            print(f"\n== {i}/{len(spec['shots'])} {name} ({kind})")
            run(kind, dest, **s)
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

    t = sp.add_parser("t2v"); common(t); t.add_argument("--size", help="e.g. 1920*1080 or 1080*1920")
    i = sp.add_parser("i2v"); common(i); i.add_argument("--image", required=True); i.add_argument("--resolution")
    k = sp.add_parser("kf2v"); common(k); k.add_argument("--first", required=True); k.add_argument("--last", required=True); k.add_argument("--resolution")
    s = sp.add_parser("shots"); s.add_argument("file"); s.add_argument("--force", action="store_true"); s.add_argument("--no-join", action="store_true")
    j = sp.add_parser("join"); j.add_argument("clips", nargs="+"); j.add_argument("--out", required=True)
    st = sp.add_parser("status"); st.add_argument("task_id")
    a = p.parse_args()

    if a.cmd in ("t2v", "i2v", "kf2v"):
        kw = {k: v for k, v in vars(a).items() if k not in ("cmd", "out") and v is not None}
        run(a.cmd, a.out, **kw)
    elif a.cmd == "shots":
        cmd_shots(a)
    elif a.cmd == "join":
        join(a.clips, a.out)
    elif a.cmd == "status":
        print(json.dumps(_req("GET", f"/api/v1/tasks/{a.task_id}"), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
