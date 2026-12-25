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

The generated rig uses weighted per-segment vertex groups and IK/finger controls.
It does not yet have sculpted blended skin weights, production motion capture cleanup,
a fully authored 70-model asset pack, or automatic speech recognition/phoneme
transcription. Rhubarb JSON is supported as the audio-alignment input. Visual
acceptance requires inspecting the rendered artifacts against the approved
`فيديو مرجعي21` target; CI passing alone is not a visual-quality sign-off.
