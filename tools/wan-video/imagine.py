"""
ImagineArt provider: image and video generation through https://api.imagine.art/v1.

One REST API for Seedance, Kling, Nano Banana, GPT Image, Grok Imagine, MiniMax, Magi,
Seedream and ImagineArt's own models. Docs: https://platform.imagine.art/llms.txt

Key: env IMAGINE_API_KEY, sent as "Authorization: Bearer <key>". It is never printed.

Each model's inputs come from GET /v1/models (no key needed). Values are converted
to the type the model wants (e.g. Kling's duration is a string), and inputs a model
does not accept are dropped with a note, so one command line works across models.
"""
import json, mimetypes, os, ssl, sys, time, urllib.error, urllib.parse, urllib.request

API = "https://api.imagine.art/v1"
ASSET_URL = "https://asset.imagine.art/processed/{id}"

# Defaults picked for a real-estate walkthrough; override with --model.
DEFAULT_MODELS = {
    "t2i": "seedream-5.5",               # stills: $0.018 / image
    "i2i": "seedream-5.5-edit",          # same look from reference images
    "t2v": "seedance-2.0-fast",
    "i2v": "seedance-2.0-fast-frames",   # supports end_image_url
    "kf2v": "seedance-2.0-fast-frames",
}
# Cheaper video option with first+last frame: minimax-h3-turbo-frames ($0.015 / s, 768P).


def _ctx():
    ca = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")
    if not ca and os.path.exists("/root/.ccr/ca-bundle.crt"):
        ca = "/root/.ccr/ca-bundle.crt"
    return ssl.create_default_context(cafile=ca) if ca else ssl.create_default_context()


def _key():
    k = os.environ.get("IMAGINE_API_KEY")
    if not k:
        sys.exit("IMAGINE_API_KEY is not set. Create a key at https://platform.imagine.art/keys "
                 "and export IMAGINE_API_KEY=...")
    return k


class ApiError(Exception):
    def __init__(self, code, body, headers):
        super().__init__(f"HTTP {code}: {body[:500]}")
        self.code, self.body, self.headers = code, body, headers


def call(method, path, body=None, auth=True):
    url = path if path.startswith("http") else API + path
    h = {"Accept": "application/json"}
    if auth:
        h["Authorization"] = f"Bearer {_key()}"
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, context=_ctx(), timeout=120) as r:
            raw = r.read().decode()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        raise ApiError(e.code, e.read().decode(errors="replace"), e.headers) from None


def _call_or_exit(method, path, body=None):
    try:
        return call(method, path, body)
    except ApiError as e:
        hints = {401: "the key is invalid, revoked or expired",
                 402: "out of credits, or the key reached its credit limit",
                 422: "the prompt was rejected by the content filter",
                 451: "the prompt was rejected as offensive",
                 410: "the model is disabled"}
        sys.exit(f"ImagineArt {method} {path} failed, {e}" + (f"\n-> {hints[e.code]}" if e.code in hints else ""))


# ---------------- models ----------------

_MODELS = None


def models():
    global _MODELS
    if _MODELS is None:
        _MODELS = {m["id"]: m for m in call("GET", "/models?limit=100", auth=False)["data"]}
    return _MODELS


def model_info(model_id):
    m = models().get(model_id)
    if not m:
        sys.exit(f"Unknown ImagineArt model '{model_id}'. Run: python3 wan.py models")
    return m


def list_models(kind=None):
    for mid, m in sorted(models().items()):
        if kind and m["type"] != kind:
            continue
        ins = []
        for i in m["inputs"]:
            s = i["name"] + ("*" if i["required"] else "")
            if i.get("values"):
                s += "=" + "|".join(map(str, i["values"]))
            elif i.get("min") is not None or i.get("max") is not None:
                s += f"={i.get('min')}..{i.get('max')}"
            ins.append(s)
        print(f"{mid:34} {m['type']:5}  " + "  ".join(ins))


def _coerce(spec, value):
    kind = spec["kind"]
    if kind == "int":
        return int(float(value))
    if kind == "bool":
        return value if isinstance(value, bool) else str(value).lower() in ("1", "true", "yes")
    if kind == "url_list":
        return value if isinstance(value, list) else [value]
    if kind == "enum" and spec.get("values"):
        vals = spec["values"]
        if value in vals:
            return value
        for v in vals:  # "720p" -> "720P", 5 -> "5"
            if str(v).lower() == str(value).lower():
                return v
        sys.exit(f"{spec['name']}={value!r} not allowed; choose one of {vals}")
    if kind == "string":
        return str(value)
    return value


def fit_inputs(model_id, inputs):
    """Keep only inputs the model accepts, converted to the right type."""
    m = model_info(model_id)
    specs = {i["name"]: i for i in m["inputs"]}
    out = {}
    for k, v in inputs.items():
        if v is None:
            continue
        if k not in specs:
            print(f"  note: {model_id} has no '{k}' input, skipped", flush=True)
            continue
        out[k] = _coerce(specs[k], v)
    missing = [n for n, s in specs.items() if s["required"] and n not in out]
    if missing:
        sys.exit(f"{model_id} needs: {', '.join(missing)}")
    return m["type"], out


# ---------------- uploads ----------------

def upload(src):
    """Public https URL as-is; local file -> ImagineArt asset URL."""
    if src.startswith("https://"):
        return src
    if src.startswith("http://"):
        sys.exit(f"Inputs must be https URLs: {src}")
    if not os.path.isfile(src):
        sys.exit(f"File not found: {src}")
    size = os.path.getsize(src)
    if size > 100 * 1024 * 1024:
        sys.exit(f"{src} is over 100 MB")
    ctype = mimetypes.guess_type(src)[0] or "application/octet-stream"
    up = _call_or_exit("POST", "/assets/files/uploads", {"content_type": ctype, "content_length": size})["data"]
    with open(src, "rb") as f:
        req = urllib.request.Request(up["upload_url"], data=f.read(), method="PUT",
                                     headers={"Content-Type": ctype})  # no auth header here
    try:
        urllib.request.urlopen(req, context=_ctx(), timeout=600).close()
    except urllib.error.HTTPError as e:
        sys.exit(f"Upload of {src} failed: HTTP {e.code} {e.read().decode(errors='replace')[:300]}")
    except urllib.error.URLError as e:
        host = urllib.parse.urlsplit(up["upload_url"]).hostname
        sys.exit(f"Upload to {host} failed ({e.reason}). If the network blocks that host, allow it.")

    deadline = time.time() + 60
    while True:
        try:
            st = call("GET", f"/assets/files/{up['id']}/status")["data"]["status"]
        except ApiError as e:
            if e.code != 500:  # a 500 while processing means keep polling
                sys.exit(f"Asset status failed, {e}")
            st = "processing"
        if st == "finished":
            break
        if st == "error":
            sys.exit(f"ImagineArt could not process {src}")
        if time.time() > deadline:
            sys.exit(f"{src} is still processing after a minute")
        time.sleep(2)
    url = ASSET_URL.format(id=up["id"])
    print(f"uploaded {os.path.basename(src)} -> {url}", flush=True)
    return url


# ---------------- generate ----------------

def generate(model_id, inputs, every=5, timeout=1800):
    """Submit, poll until completed, return (type, [urls])."""
    mtype, inputs = fit_inputs(model_id, inputs)
    r = _call_or_exit("POST", f"/{mtype}/generate", {"model": model_id, "input": inputs})
    gid = r["data"]["id"]
    print(f"generation {gid} submitted ({model_id})", flush=True)
    start, last = time.time(), None
    while True:
        time.sleep(every)
        try:
            d = call("GET", f"/generations/{gid}/status")["data"]
        except ApiError as e:
            if e.code == 429:
                time.sleep(int(e.headers.get("Retry-After", 5)))
                continue
            if e.code >= 500:
                continue
            sys.exit(f"Status of {gid} failed, {e}")
        st = d.get("status")
        if st != last:
            print(f"  [{int(time.time() - start)}s] {st}", flush=True)
            last = st
        if st == "completed":
            items = d.get("videos") or d.get("images") or []
            urls = [x["url"] if isinstance(x, dict) else x for x in items]
            if not urls:
                sys.exit(f"Generation {gid} completed without output URLs")
            if d.get("credits") is not None:
                print(f"  credits: {d['credits']}", flush=True)
            return mtype, urls
        if st == "failed":
            sys.exit(f"Generation {gid} failed (credits are refunded): {json.dumps(d.get('error'), ensure_ascii=False)}")
        if time.time() - start > timeout:
            sys.exit(f"Generation {gid} still running after {timeout}s; check later with: wan.py status {gid} --provider imagine")


def status(gid):
    return _call_or_exit("GET", f"/generations/{gid}/status")


def build_inputs(kind, prompt, image=None, first=None, last=None, images=None, resolution=None,
                 duration=None, aspect=None, size=None, orientation=None, audio=None, extra=None):
    inp = {"prompt": prompt}
    if kind in ("i2v", "kf2v"):
        inp["image_url"] = upload(image or first)
    if kind == "kf2v":
        inp["end_image_url"] = upload(last)
    if kind == "i2i":
        inp["image_urls"] = [upload(p) for p in (images or [])]
    if resolution:
        inp["resolution"] = resolution
    if duration:
        inp["duration"] = duration
    if not aspect and size:
        w, h = (int(x) for x in size.replace("x", "*").split("*"))
        aspect = "9:16" if h > w else "1:1" if h == w else "16:9"
    if not aspect and orientation:
        aspect = {"portrait": "9:16", "square": "1:1", "landscape": "16:9"}[orientation]
    if aspect:
        inp["aspect_ratio"] = aspect
    if audio is not None:
        inp["generate_audio"] = audio
    for kv in extra or []:
        k, _, v = kv.partition("=")
        try:
            inp[k] = json.loads(v)
        except ValueError:
            inp[k] = v
    return inp


def run(kind, out, download, model=None, **kw):
    for k in ("negative", "seed", "name"):
        kw.pop(k, None)
    model = model or DEFAULT_MODELS[kind]
    mtype, urls = generate(model, build_inputs(kind, **kw))
    saved = []
    base, ext = os.path.splitext(out)
    if not ext:
        ext = ".mp4" if mtype == "video" else ".png"
    for n, url in enumerate(urls):
        dest = f"{base}{'' if n == 0 else f'_{n + 1}'}{ext}"
        saved.append(download(url, dest))
    return saved[0]
