# OXYGEN Forge

OXYGEN Forge is a modular toolkit for procedural stylized 3D animated story production.

## Install and start
```bash
python -m pip install -e .
oxygen-forge doctor
oxygen-forge new-project --name Episode01 --out projects
oxygen-forge character --seed 42 --name Hero --out projects/Episode01/assets/characters/hero.json
oxygen-forge render projects/Episode01
```

## Current capabilities
- Project scaffolding, validation, JSON character presets and deterministic character variations.
- Procedural Blender character geometry (head, facial features, selectable hair silhouettes, hoodie and sleeves) and a basic editable root/spine/head bone hierarchy.
- Background Blender scene generation, PNG frame sequence rendering, FFmpeg H.264 encoding and ffprobe FPS/resolution QC through `oxygen-forge render`.
- Timeline/action/shot planning, camera presets, environment registry, subtitles and audio helper modules.
- Automated Python tests in GitHub Actions.

## Honest production boundary
The included character rig uses rigid bone parenting, not deforming skin weights. Full IK/FK controls, production facial shape keys, phoneme lip-sync, a large curated mesh/wardrobe library, procedural environment catalog, render farm, and visual reference matching are not complete. Blender/FFmpeg must be installed on the machine that runs `oxygen-forge render`; uploading code to GitHub does not install them on a user's device. See [docs/PRODUCTION.md](docs/PRODUCTION.md) and [docs/ROADMAP.md](docs/ROADMAP.md).
