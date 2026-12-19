# Wan video tool (Alibaba)

A small script that uses Alibaba's **Wan** models (via DashScope / Model Studio) to build a
real-estate walkthrough video: tower exterior, then a fly-in through the window, then room to room.

Needs Python 3 only (no packages). `ffmpeg` is used only to join the clips.

## Setup
- API key from Alibaba Cloud **Model Studio, API Keys**.
- Outside the Claude cloud session: `export DASHSCOPE_API_KEY=sk-...`
- Key from the China (Beijing) region instead of International (Singapore)?
  `export DASHSCOPE_BASE_URL=https://dashscope.aliyuncs.com`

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
