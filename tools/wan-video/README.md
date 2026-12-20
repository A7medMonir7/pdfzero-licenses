# AI video tool (Alibaba Wan or Magic Hour)

A small script that uses Alibaba's **Wan** models (via DashScope / Model Studio) or **Magic Hour** to build a
real-estate walkthrough video: tower exterior, then a fly-in through the window, then room to room.

Needs Python 3 only (no packages). `ffmpeg` is used only to join the clips.

## Setup
- API key from Alibaba Cloud **Model Studio, API Keys**.
- Outside the Claude cloud session: `export DASHSCOPE_API_KEY=sk-...`
- Key from the China (Beijing) region instead of International (Singapore)?
  `export DASHSCOPE_BASE_URL=https://dashscope.aliyuncs.com`

## Magic Hour
Add `--provider magichour` to any command (or `export VIDEO_PROVIDER=magichour`, or put
`"provider": "magichour"` in the `defaults` of `shots.json`).
- Key: `export MAGIC_HOUR_API_KEY=mh_live_...` (outside the Claude cloud session).
- Default model `ltx-2.5` at `480p`, which the free plan allows (free clips up to 10 s).
- Better quality on a paid plan: `--model kling-3.0 --resolution 1080p` or `--model seedance-2.5`.
  First+last frame (`kf2v`) works with models that support an end frame, such as
  ltx-2.5, kling-3.0, seedance-1.5/2.x, wan-3.0, veo3.1.

## Quick use
```bash
# one image -> clip
python3 wan.py i2v --image images/01_tower.png --prompt "slow drone push-in..." --out out/tower.mp4

# move between two shots (first frame -> last frame)
python3 wan.py kf2v --first images/02_living.png --last images/03_kitchen.png \
  --prompt "smooth steadicam from living room into kitchen" --out out/living_kitchen.mp4

# text only
python3 wan.py t2v --prompt "luxury tower at golden hour" --size 1920*1080 --out out/t2v.mp4
```

## Whole walkthrough in one go
1. Put your stills in `images/` (01_tower.png, 02_living.png, ...). Use the same style in all of them.
2. Copy `shots.example.json` to `shots.json` and edit the prompts.
3. `python3 wan.py shots shots.json` generates every clip in `out/` and joins them into
   `out/walkthrough.mp4`. Clips that already exist are skipped, so a failed run can be resumed.
   Use `--force` to regenerate them.

Model names can be overridden with `--model` (or `"model"` per shot), for example a newer Wan version.
