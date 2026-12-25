# OXYGEN Forge hybrid 2D + 3D production

OXYGEN Forge is a dual-renderer production engine. The original Canvas project is
not a legacy demo to discard: it remains the authoritative 2D renderer and art
source. Blender is the independent 3D renderer. Both are orchestrated by the
same Python CLI and can contribute shots to one edit.

## Preserved 2D source

- `index.html`: live six-scene preview and frame scrubber.
- `draw.js`, `rain.js`: shared drawing primitives and the original rain story.
- `details.js`, `timing.js`: V3 scene layers and measured feature/timing data.
- `settings.js`: editable art, copy, and sound settings.
- `scripts/render.py`, `scripts/mix.py`: original Playwright/Chromium + FFmpeg render and soundtrack.
- `references/frames`, `references/sheets`, `references/timing`: visual and timing acceptance references.
- `assets/line*.wav`, `assets/font.woff2`: original demo audio and font.

These files are intentionally not rewritten by the 3D implementation.

## Unified 2D entry point

From the repository root:

```bash
pip install -e .
pip install -r requirements.txt
python -m playwright install chromium
oxygen-forge render-2d rain --out renders/2d
oxygen-forge render-2d all --out renders/2d-all
oxygen-forge render-2d verdict --width 1920 --version 3 --edit '{"browLift":2}'
```

The adapter in `oxygen_forge/twod/renderer.py` calls the original
`scripts/render.py`; it does not fork the artwork. The original renderer outputs
25 fps H.264. Its dependencies are separate from Blender's dependencies.

## 3D entry point

```bash
oxygen-forge new-project --name OXYGEN_Episode
oxygen-forge render projects/OXYGEN_Episode
```

3D projects use the Blender scene builder and configured 60 fps default.

## Hybrid editorial contract

Use a shot manifest to identify each shot's renderer (`2d` or `3d`), source
scene/project, in/out frame, fps, and output path. Preserve source frame rates
and use explicit frame-rate conversion at the editorial boundary; never silently
reinterpret 25 fps 2D footage as 60 fps. Keep narration, mix, subtitles, shot
order and final QC at the production layer. A fully automatic mixed-timeline
editor and common animation interchange are still completion gates, not claimed
as implemented by this adapter.

## Acceptance gates

- Render all six original 2D scenes and verify each MP4 with FFprobe.
- Render a 3D hero preview and inspect actual decoded frames.
- Confirm 2D art, timing, audio and original project files remain intact.
- For mixed edits, check frame-rate conversion, audio sync, aspect ratio and
  transitions at every 2D/3D boundary.
