#!/usr/bin/env python3
"""
Make a vertical 9:16 reel: a curved screen on a dark red stage, a title on top,
shots (stills or video clips) playing on the screen with slow zoom and crossfades,
a small label card per shot, and an outro card.

    python3 reel.py reel.json

reel.json:
{
  "out": "out/reel.mp4",
  "title": "VILLA 661 · SEDRA 2",
  "subtitle": "AI walkthrough · ground floor 150 m²",
  "footer": "Interior visuals are AI-generated for illustration",
  "shot_seconds": 4.0, "fade_seconds": 0.7,
  "shots": [
    {"src": "images/01.jpg", "label": "THE COMMUNITY", "sub": "Sedra 2", "zoom": "in"},
    {"src": "out/02_clip.mp4", "label": "VILLA 661"}          # a video plays as is
  ],
  "outro": {"title": "VILLA 661", "sub": "Ground floor · 150 m²", "seconds": 2.5}
}
Paths are relative to the JSON file. Needs numpy, Pillow and ffmpeg.
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
SW, SH = 1080, 608            # screen content (16:9)
SCREEN_Y = 640                # top of the screen area on the canvas
CURVE = 0.10                  # how much shorter the screen is at the centre than at the edges

FONT_DIRS = ["/usr/share/fonts", "/usr/local/share/fonts", os.path.expanduser("~/.fonts"), "C:/Windows/Fonts"]


def font(names, size):
    for d in FONT_DIRS:
        for root, _, files in os.walk(d):
            for n in names:
                if n in files:
                    return ImageFont.truetype(os.path.join(root, n), size)
    return ImageFont.load_default(size)


F_BOLD = lambda s: font(["Inter-Bold.ttf", "Inter-Bold.otf", "DejaVuSans-Bold.ttf", "arialbd.ttf"], s)
F_MED = lambda s: font(["Inter-Medium.ttf", "Inter-Medium.otf", "DejaVuSans.ttf", "arial.ttf"], s)
F_SERIF = lambda s: font(["DejaVuSerif.ttf", "times.ttf"], s)


# ---------------- stage (static background) ----------------

def stage(title, subtitle, footer):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # red light from above the screen, falling off to near-black
    d = np.sqrt(((xx - W / 2) / (W * 0.9)) ** 2 + ((yy - 520) / (H * 0.55)) ** 2)
    t = np.clip(1 - d, 0, 1) ** 1.6
    base = np.array([18, 2, 4], np.float32)
    hot = np.array([150, 10, 18], np.float32)
    img = base + (hot - base) * t[..., None]
    bg = Image.fromarray(img.clip(0, 255).astype(np.uint8))

    # red LED strip under the screen, with glow
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    g = ImageDraw.Draw(glow)
    y0 = SCREEN_Y + SH + 70
    g.rectangle([0, y0, W, y0 + 46], fill=(255, 20, 30))
    glow = glow.filter(ImageFilter.GaussianBlur(28))
    sharp = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(sharp).rectangle([0, y0 + 12, W, y0 + 34], fill=(230, 10, 20))
    bg = Image.fromarray(np.clip(np.asarray(bg, np.int16) + np.asarray(glow, np.int16) * 1.3
                                 + np.asarray(sharp, np.int16) * 0.6, 0, 255).astype(np.uint8))

    d = ImageDraw.Draw(bg)
    # stand under the screen
    cx = W // 2
    d.polygon([(cx - 95, SCREEN_Y + SH + 20), (cx + 95, SCREEN_Y + SH + 20),
               (cx + 120, H - 380), (cx - 120, H - 380)], fill=(6, 1, 2))
    # dark floor
    floor = Image.new("L", (W, H), 0)
    ImageDraw.Draw(floor).rectangle([0, H - 380, W, H], fill=255)
    floor = floor.filter(ImageFilter.GaussianBlur(40))
    bg = Image.composite(Image.new("RGB", (W, H), (4, 0, 1)), bg, floor)
    d = ImageDraw.Draw(bg)

    # title + subtitle
    def centred(text, f, y, fill):
        w = d.textlength(text, font=f)
        d.text(((W - w) / 2, y), text, font=f, fill=fill)
    centred(title, F_BOLD(64), 370, (255, 255, 255))
    centred(subtitle, F_MED(36), 455, (240, 214, 214))
    if footer:
        centred(footer, F_MED(24), H - 150, (150, 110, 112))
    return np.asarray(bg, np.float32)


# ---------------- curved screen warp ----------------

def warp_maps():
    """For each canvas pixel in the screen band: which content pixel it shows (or -1)."""
    u = (np.arange(SW) - SW / 2) / (SW / 2)
    h = SH * (1 - CURVE + CURVE * u ** 2)          # column height on the canvas
    band = int(SH + 4)
    ys = np.arange(band)[:, None]
    top = (SH - h) / 2                              # centre each column vertically
    src_y = (ys - top[None, :]) / h[None, :] * SH
    valid = (src_y >= 0) & (src_y < SH)
    src_y = np.clip(src_y, 0, SH - 1).astype(np.int32)
    src_x = np.broadcast_to(np.arange(SW)[None, :], src_y.shape)
    # soft dark frame along the curved edges
    edge = np.minimum(ys - top[None, :], top[None, :] + h[None, :] - ys)
    shade = np.clip(edge / 6.0, 0, 1)
    return src_y, src_x, valid, shade


# ---------------- shots ----------------

def cover(img, w, h):
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    l, t = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((l, t, l + w, t + h))


def still_frames(path, n, zoom="in"):
    base = cover(Image.open(path).convert("RGB"), int(SW * 1.2), int(SH * 1.2))
    for i in range(n):
        p = i / max(n - 1, 1)
        p = p * p * (3 - 2 * p)                     # ease in-out
        if zoom in ("left", "right"):              # gentle pan at a fixed small zoom
            z = 1.1
        else:
            z = 1.0 + 0.16 * (p if zoom == "in" else 1 - p)
        cw, ch = base.width / z, base.height / z
        dx = {"left": -1, "right": 1}.get(zoom, 0) * (base.width - cw) * (p - 0.5)
        l = min(max((base.width - cw) / 2 + dx, 0), base.width - cw)
        t = (base.height - ch) / 2
        yield base.resize((SW, SH), Image.BILINEAR, box=(l, t, l + cw, t + ch))


def video_frames(path, n):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-vf",
           f"fps={FPS},scale={SW}:{SH}:force_original_aspect_ratio=increase,crop={SW}:{SH}",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    last = None
    for _ in range(n):
        buf = p.stdout.read(SW * SH * 3)
        if len(buf) == SW * SH * 3:
            last = Image.frombuffer("RGB", (SW, SH), buf)
        if last is None:
            sys.exit(f"Could not read video {path}")
        yield last                                  # hold the last frame if the clip is short
    p.kill()


def clip_seconds(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    return float(out or 0)


def label_card(frame, label, sub, alpha):
    if not label or alpha <= 0:
        return frame
    f1, f2 = F_SERIF(40), F_MED(22)
    tmp = ImageDraw.Draw(frame)
    w = int(max(tmp.textlength(label, font=f1), tmp.textlength(sub or "", font=f2))) + 56
    h = 104 if sub else 76
    x, y = 44, SH - h - 40
    card = Image.new("RGBA", (w, h), (12, 8, 6, int(170 * alpha)))
    d = ImageDraw.Draw(card)
    d.rectangle([0, 0, 3, h], fill=(214, 170, 110, int(255 * alpha)))
    d.text((26, 14), label, font=f1, fill=(255, 255, 255, int(255 * alpha)))
    if sub:
        d.text((28, 66), sub.upper(), font=f2, fill=(214, 190, 160, int(255 * alpha)))
    out = frame.convert("RGBA")
    out.alpha_composite(card, (x, y))
    return out.convert("RGB")


def outro_frame(title, sub, alpha):
    img = Image.new("RGB", (SW, SH), (10, 6, 6))
    d = ImageDraw.Draw(img)
    f1, f2 = F_SERIF(92), F_MED(30)
    c = lambda v: tuple(int(v[i] * alpha + 10 * (1 - alpha)) for i in range(3))
    w = d.textlength(title, font=f1)
    d.text(((SW - w) / 2, SH / 2 - 90), title, font=f1, fill=c((255, 255, 255)))
    w = d.textlength(sub, font=f2)
    d.text(((SW - w) / 2, SH / 2 + 30), sub.upper(), font=f2, fill=c((214, 190, 160)))
    return img


# ---------------- main ----------------

def main():
    spec_path = sys.argv[1]
    spec = json.load(open(spec_path, encoding="utf-8"))
    base_dir = os.path.dirname(os.path.abspath(spec_path))
    rel = lambda p: p if os.path.isabs(p) else os.path.join(base_dir, p)
    shot_s, fade_s = spec.get("shot_seconds", 4.0), spec.get("fade_seconds", 0.7)
    fade_n = int(fade_s * FPS)

    bg = stage(spec["title"], spec.get("subtitle", ""), spec.get("footer", ""))
    src_y, src_x, valid, shade = warp_maps()
    band = src_y.shape[0]

    # build the content stream: list of generators with their lengths
    segments = []
    for s in spec["shots"]:
        src = rel(s["src"])
        if src.lower().endswith((".mp4", ".mov", ".webm")):
            n = int(min(s.get("seconds", clip_seconds(src)), clip_seconds(src)) * FPS)
            gen = video_frames(src, n)
        else:
            n = int(s.get("seconds", shot_s) * FPS)
            gen = still_frames(src, n, s.get("zoom", "in"))
        segments.append((gen, n, s.get("label"), s.get("sub")))
    outro = spec.get("outro")

    out = rel(spec.get("out", "out/reel.mp4"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                            "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out],
                           stdin=subprocess.PIPE)

    def emit(content, fade_to_black=1.0):
        c = np.asarray(content, np.float32)
        frame = bg.copy()
        warped = c[src_y, src_x] * shade[..., None] * fade_to_black
        region = frame[SCREEN_Y:SCREEN_Y + band]
        region[valid] = warped[valid]
        enc.stdin.write(frame.clip(0, 255).astype(np.uint8).tobytes())

    total = 0
    prev_tail = []                                  # last fade_n frames of the previous shot
    for k, (gen, n, label, sub) in enumerate(segments):
        frames = []
        for i, fr in enumerate(gen):
            a = min(1.0, i / (0.5 * FPS), (n - 1 - i) / (0.4 * FPS)) if label else 0
            frames.append(label_card(fr, label, sub, max(0.0, a)))
        print(f"shot {k + 1}/{len(segments)}: {label or ''} ({n} frames)", flush=True)
        # crossfade with the tail of the previous shot
        head = frames[:fade_n] if prev_tail else []
        for i, (a, b) in enumerate(zip(prev_tail, head)):
            t = (i + 1) / (len(head) + 1)
            emit(Image.blend(a, b, t)); total += 1
        body = frames[len(head):]
        keep = body[-fade_n:] if k < len(segments) - 1 or outro else []
        for i, fr in enumerate(body[:len(body) - len(keep)]):
            fade_in = min(1.0, (total + 1) / (0.6 * FPS)) if k == 0 else 1.0
            emit(fr, fade_in); total += 1
        prev_tail = keep

    if outro:
        n = int(outro.get("seconds", 2.5) * FPS)
        for i in range(n):
            a = min(1.0, i / (0.6 * FPS))
            o = outro_frame(outro["title"], outro.get("sub", ""), a)
            if i < len(prev_tail):
                o = Image.blend(prev_tail[i], o, (i + 1) / (len(prev_tail) + 1))
            end_fade = min(1.0, (n - 1 - i) / (0.5 * FPS))
            emit(o, end_fade); total += 1

    enc.stdin.close()
    enc.wait()
    print(f"saved {out} ({total / FPS:.1f}s, {W}x{H})")


if __name__ == "__main__":
    main()
