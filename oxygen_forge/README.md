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

## Runtime requirements
Blender and FFmpeg must be installed on the machine that runs `oxygen-forge render`. Uploading code to GitHub does not install them on a user's device.


## Expanded production features

- 70 editable character presets: `oxygen-forge characters`.
- Articulated arm/forearm/hand/finger and leg chains with IK targets and Armature modifiers.
- Expression keys and phoneme/viseme timeline; generate Rhubarb cues with
  `oxygen-forge lipsync voice.wav --out projects/episode/audio/rhubarb.json`.
- Sixteen procedural story environments and three cinematic lighting rigs.
- Camera blocking, explainer/react/walk/idle body acting, 1080p/60fps episode defaults.
- Optional dialogue/music/SFX stems in the project's `audio/` directory are mixed
  and muxed into the final MP4 master.

New projects default to 1920x1080, 60 fps and a three-minute (10,800-frame) timeline.
The CI suite uses short low-resolution smoke renders plus a dedicated three-frame
1920x1080/60fps render to validate the delivery profile.

### Current technical boundary

The generated rig now runs a smooth neighboring-bone weight pass; this is not a substitute for artist-authored topology, corrective shape keys, or muscle simulation. The 70 entries remain procedural presets, not 70 separately authored models.

Automatic local speech transcription is available with `pip install -e .[asr]` and the separately installed Rhubarb executable: `oxygen-forge lipsync-auto dialogue.wav --out audio/rhubarb.json`. See `docs/PRODUCTION_ASR.md` and `docs/COMPLETION_GATES.md`. A full three-minute render and visual approval against `فيديو مرجعي21` remain release gates; CI smoke renders do not certify them.
