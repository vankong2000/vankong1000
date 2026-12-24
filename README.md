# What If Story Video

A free Claude skill that plans, voices, animates and checks **"What if you could…?"** cartoon stories.

You get expressive characters, prop close-ups, comic twists and French/English timing. Every picture is drawn by code on an HTML canvas and exported to MP4 on your own computer, with no AI video generator and no API key.

![What if you could pause the rain?](assets/preview.gif)

**[Watch the 12-second demo with sound](demo.mp4)**: *What if you could pause the rain?*

## What it can draw

| | | |
|---|---|---|
| ![rain](references/frames/rain_0010.jpg) | ![speed](references/frames/speed_0035.jpg) | ![rank](references/frames/rank_0010.jpg) |
| **rain**: the full demo story | **speed**: a watch locks a number | **rank**: two results compared |
| ![bottle](references/frames/bottle_0125.jpg) | ![grip](references/frames/grip_0018.jpg) | ![verdict](references/frames/verdict_0038.jpg) |
| **bottle**: a label gets translated | **grip**: a touch starts a hidden timer | **verdict**: coach, result, shocked rival |

## What's inside

| Path | What it is |
|---|---|
| `SKILL.md` | The skill: the workflow Claude follows, from script to checked MP4 |
| `index.html` | Live preview of all six scenes, with play and a frame slider |
| `settings.js` | The easy edits: colours, numbers, text, timing, sound levels |
| `details.js`, `timing.js` | The current (V3) scene drawing and its feature positions |
| `draw.js`, `rain.js` | Shared drawing helpers, earlier versions, and the rain story |
| `scripts/render.py` | Exports any scene to a 1920x1080, 25 fps MP4 |
| `scripts/mix.py` | Builds the music, sound effects and voice mix for the demo |
| `references/Direction.md` | Story structure, shot choices, voice direction and sound |
| `references/Detail.md` | Character acting and prop checks, scene by scene |
| `references/Workshop.md` | Render commands, every control, and the demo explained line by line |
| `references/timing/` | Measured shot lengths, word counts and stress times for three long stories |
| `references/frames/` | 17 full-size example frames made by this skill |
| `references/sheets/` | 6 contact sheets, one per scene |
| `assets/` | Font, the six demo voice takes and the preview |

## Install

1. Clone it into your Claude skills folder:

   ```sh
   git clone https://github.com/techfireco/what-if-story-video.git ~/.claude/skills/what-if-story-video
   ```

2. Install what the renderer needs. You also need Python 3.12 or newer and [ffmpeg](https://ffmpeg.org/).

   ```sh
   cd ~/.claude/skills/what-if-story-video
   python3 -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   python -m playwright install chromium
   ```

3. In Claude Code, say: *"Use the what-if-story-video skill and make a story about what if you could pause time at school."*

## Try it without Claude

Open `index.html` in a browser to preview the scenes, or render them:

```sh
python scripts/render.py rain
python scripts/render.py all
python scripts/render.py speed --edit '{"speed":"125","units":"km/h"}' --out changed
```

The MP4 files land in `renders/`, or in the folder you give to `--out`.

## Notes

- The picture is 16:9. Vertical video needs the scenes to be laid out again; see *Reframe* in `references/Workshop.md`.
- Only the `rain` demo has sound. The other five scenes are silent inserts.
- The `bottle` scene uses Japanese text, so install a Japanese font such as Noto Sans CJK JP if you see empty boxes.
- Make the story, characters and voice your own. Use the example scenes to learn the style, not as finished content.

## Credits and license

- Code and docs: MIT (see `LICENSE`).
- Font: Open Sans, SIL Open Font License (see `assets/FontLicense.txt`).
- Demo voice: synthetic, made with Kokoro v1.0.
- The storytelling and look were studied from the TOI TOI YouTube channel. This project is not affiliated with it, and none of its video, audio, frames or dialogue is included.

Made by [TechFireco](https://github.com/techfireco).
