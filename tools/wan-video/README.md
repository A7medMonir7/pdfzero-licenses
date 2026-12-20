# AI image + video tool (ImagineArt, Alibaba Wan or Magic Hour)

A small script that uses **ImagineArt**, Alibaba's **Wan** models (via DashScope / Model Studio) or **Magic Hour** to build a
real-estate walkthrough video: tower exterior, then a fly-in through the window, then room to room.

Needs Python 3 only (no packages). `ffmpeg` is used only to join the clips.

## Setup
- API key from Alibaba Cloud **Model Studio, API Keys**.
- Outside the Claude cloud session: `export DASHSCOPE_API_KEY=sk-...`
- Key from the China (Beijing) region instead of International (Singapore)?
  `export DASHSCOPE_BASE_URL=https://dashscope.aliyuncs.com`

## ImagineArt (images + video)
One API for Seedance, Kling, Nano Banana, GPT Image, Grok Imagine, MiniMax, Magi, Seedream and
ImagineArt's own models. Docs: https://platform.imagine.art/llms.txt
- Key: create one at https://platform.imagine.art/keys, then `export IMAGINE_API_KEY=...`.
  In the Claude cloud session the network proxy adds the key, so run with `IMAGINE_API_KEY=proxy-injected`.
- Add `--provider imagine` (or `export VIDEO_PROVIDER=imagine`).
- `python3 wan.py models` lists every model and its inputs (`*` = required), live from the API.
- Defaults: `seedream-5.5` for images ($0.018 each), `seedance-2.0-fast-frames` for video
  (supports a last frame). Cheaper video with a last frame: `--model minimax-h3-turbo-frames`.
- Inputs are checked against the model: values are converted to the right type
  (`720p` -> `720P`, Kling's duration as a string), and inputs the model lacks are skipped with a note.
- Any other input: `--input key=value` (repeatable), e.g. `--input generate_audio=true`.
- Local images are uploaded for you; public https URLs are passed as they are.

```bash
export VIDEO_PROVIDER=imagine
# stills
python3 wan.py t2i --prompt "luxury tower at golden hour..." --aspect 16:9 --out out/tower.png
# same look for an interior, using the tower as reference (repeat --image for more)
python3 wan.py i2i --image out/tower.png --prompt "penthouse living room in this tower..." --out out/living.png
# camera move between two stills
python3 wan.py kf2v --first out/tower.png --last out/living.png --duration 5 \
  --prompt "fly through the window into the living room" --out out/fly_in.mp4
```

`shots.imagine.json` does the whole thing from text alone: makes the stills (tower, living,
kitchen, master), then the camera moves between them, then joins the clips:
`python3 wan.py shots shots.imagine.json`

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
