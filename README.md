# OXYGEN Forge — 2D Cartoon Production

OXYGEN Forge is now centered on the original editable **2D cartoon** production system for IF OXYGEN. The Blender/Three.js work remains isolated as an optional experimental backend; it is not the default character or episode pipeline.

## Primary 2D engine

The hand-authored Canvas scenes are the source of truth:
- `index.html`, `draw.js`, `rain.js`, `details.js`, `timing.js`, `settings.js`
- Unified Python command: `oxygen-forge render-2d`
- Scenes: `speed`, `rank`, `bottle`, `grip`, `rain`, `verdict`, or `all`
- Delivery: 1920×1080, 60 fps MP4 by default. FFmpeg motion-compensated interpolation converts the original 25 fps Canvas animation to the delivery rate.

Install:
```bash
python -m pip install -e .
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Render:
```bash
oxygen-forge render-2d rain --out renders/2d
oxygen-forge render-2d all --out renders/all
```

## Main character direction

The 2D IF OXYGEN hero uses a cyan/turquoise gradient face, dark graphic contour, recognizable spiky cyan/blue hair and a dark charcoal hoodie. The first Canvas adaptation pass is in `rain.js` and `settings.js`; it still requires a reviewed turnaround sheet and acting tests before final approval.

## Quality gates

Run the dedicated GitHub Actions workflow **OXYGEN Forge — 2D Cartoon Production**. It renders all six scenes and validates the actual MP4 dimensions and frame rate before uploading the clips.

A green workflow confirms technical render success, not final artistic approval. Review the rendered frames for character consistency, line quality, acting, backgrounds and transitions before calling a full episode ready.

See `oxygen_forge/twod/STYLE_GUIDE.md` for the approved art direction and acceptance criteria. The 3D Blender route is retained as a separate experimental backend only.
