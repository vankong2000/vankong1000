# OXYGEN Forge — Hybrid 2D / 3D Cartoon Production

OXYGEN Forge is the production toolkit for IF OXYGEN. It supports two deliberately separate visual pipelines so that each episode can match its reference style:

- **3D cartoon (Blender):** procedural characters, articulated rigs, facial performance, environments, cameras, lighting and native 60 fps scene rendering. This is the primary route for the volumetric 3D look in reference videos 1–3.
- **2D vector cartoon (Canvas):** hand-authored flat characters and graphic scenes for references such as reference 21. This route remains separate and must not be mistaken for the 3D character pipeline.

## Project layout

- `oxygen_forge/blender/` — Blender character construction, rigging, animation, environments and rendering.
- `oxygen_forge/animation/` — body motion and performance helpers.
- `oxygen_forge/assets/characters/` — editable JSON character specifications and library.
- `oxygen_forge/twod/` — 2D Canvas production adapter and style guide.
- `frontend/threejs/` — browser-based 3D editor and smoke test.
- `oxygen_forge/docs/` — reference audits, production gates and pipeline documentation.

## Install

Use Python 3.11+, Blender, FFmpeg/FFprobe and Node.js 22+.

```bash
python -m pip install -e .
python -m pip install -r oxygen_forge/requirements.txt
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Create and render a Blender project

```bash
python -m oxygen_forge.cli new-project --name Episode-001 --out projects
python -m oxygen_forge.cli render projects/Episode-001
```

Edit the generated `project.json` and `performance.json` to control cast, proportions, hair, wardrobe, colors, expressions, performance cues, resolution, frame range and frame rate. Set Blender scene fps to 60 for native 60 fps animation; do not treat interpolation of 25 fps source footage as equivalent.

## Render 2D scenes

```bash
python -m oxygen_forge.cli render-2d rain --out renders/2d
python -m oxygen_forge.cli render-2d all --out renders/all
```

## Reference-driven art direction

- References 1–3: volumetric 3D cartoon characters, modeled limbs/hands, readable facial acting, depth-rich sets, deliberate camera coverage, lighting and shadows.
- Reference 21: 2D vector/cartoon artwork with clean outlines, flat colors, expressive acting, park setting, wrist-device insert shots and weather/prop effects.

See `oxygen_forge/docs/REFERENCE_21_AUDIT.md`, `oxygen_forge/docs/3D_PRODUCTION_RELEASE_GATES.md` and `oxygen_forge/twod/STYLE_GUIDE.md`.

## Quality gates and truthful status

Run **OXYGEN Forge CI** for browser, Blender runtime, character catalog, rig, Python, 2D smoke tests and end-to-end render checks. A green CI run proves the scripted checks passed; it does not by itself prove artistic quality. Inspect the rendered MP4 and preview frames for silhouette, hands, facial features, clothing, animation, camera composition, contact shadows and environment before approving a production episode.

The character catalog is procedural and editable; its entry count is not a claim that every character is a separately sculpted, hand-authored hero asset.
