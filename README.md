# OXYGEN Forge — Hybrid 2D + 3D Story Production

OXYGEN Forge combines the original editable Canvas 2D story engine with a procedural Blender 3D engine. The original 2D artwork is preserved and exposed through the same Python CLI; Blender adds a separate 3D production path.

## Two render engines

| Engine | Source | Native output |
|---|---|---|
| 2D Canvas | `index.html`, `draw.js`, `rain.js`, `details.js`, `timing.js`, `settings.js` | H.264 MP4, 1920×1080, 25 fps |
| 3D Blender | `oxygen_forge/blender/`, character/environment libraries | H.264 MP4, project-configured resolution and fps (default 1080p/60) |

## Existing 2D scenes preserved

- `rain`: complete story demonstration with original soundtrack
- `speed`, `rank`, `bottle`, `grip`, `verdict`: editable scene inserts
- 17 measured reference frames, six contact sheets, timing CSVs, original voice takes, font, and visual direction notes remain in the repository.

## Quick start

Install Python dependencies, FFmpeg, and Playwright Chromium:

```bash
python -m pip install -e .
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Render an original 2D scene through the unified OXYGEN CLI:

```bash
oxygen-forge render-2d rain --out renders/2d
oxygen-forge render-2d all --out renders/all-2d
oxygen-forge render-2d verdict --edit '{"browLift":2}'
```

Preview the original 2D controls directly by opening `index.html`.

Create and render a 3D project:

```bash
oxygen-forge new-project --name Episode01
oxygen-forge render projects/Episode01
```

## Hybrid workflow

A production can use the 2D Canvas backend for graphic, fast-cut, prop and expressive insert shots, and Blender for 3D character acting and environments. The two backends retain their native frame rates; frame-rate conversion must be explicit in the edit. A fully automatic mixed timeline editor remains a tracked completion gate, not a feature falsely presented as finished.

See [the hybrid architecture and acceptance gates](oxygen_forge/docs/HYBRID_2D_3D.md), [production guide](oxygen_forge/docs/PRODUCTION.md), and [completion gates](oxygen_forge/docs/COMPLETION_GATES.md).

## Important status

The repository contains working 2D scene source and a Blender production prototype with CI smoke tests. It is not yet certified for polished full-length episodes. Full-length renders, dialogue-level lip-sync validation, deformation review, and mixed-timeline acceptance must pass before production sign-off.
