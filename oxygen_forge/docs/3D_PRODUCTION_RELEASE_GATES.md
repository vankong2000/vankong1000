# OXYGEN Forge — 3D production and release gates

## Production target
OXYGEN Forge is a Blender-first 3D cartoon pipeline. The legacy Canvas renderer is retained only for compatibility and must not be treated as the character-production renderer.

## Current implemented building blocks
- Procedural Blender character builder with independently constructed head, face, hair, hoodie/outfit, limbs, palms, fingers and thumbs.
- Advanced humanoid armature with deform chains, IK targets, wrist/ankle rotation controls, and an IK/FK blend property.
- Smooth-weight pass, body motion presets, facial expression/viseme cues, camera animation, environment and lighting setup.
- Three.js browser scene/editor bridge and Python CLI for project creation and rendering.
- A JSON character catalog with editable proportions, hair, outfit and color attributes.

## Mandatory validation before a production claim
1. Run the full GitHub Actions CI workflow, including Blender headless runtime checks, the complete character-catalog build, rig assertions, Python tests, and end-to-end MP4 rendering.
2. Inspect the uploaded preview images and video visually. A green CI result proves the scripted checks passed; it does not prove that the art direction matches the references.
3. Confirm the final encoded file with FFprobe: 1920x1080, 60/1 fps, expected duration and frame count, H.264 video, and audio streams when the episode requires audio.
4. Check that the hero silhouette, hands/fingers, facial features, clothing, contact/shadow, camera framing and environment read correctly at both wide and close shots.
5. Compare representative shots against the analyzed reference contact sheets. Do not infer motion quality from still frames alone.

## Character-library truth in reporting
The catalog currently consists of procedural character specifications, not dozens of separately sculpted, hand-authored hero assets. Report the exact catalog count and QC results from the latest Blender run. Do not call the library production-approved solely because JSON entries exist.

## Reference source safety
The source repository `vankong2000/vankong` is read-only. All engine code and analysis workflows belong in `vankong2000/vankong1000`. Reference 21 is stored without an extension and has been identified by its Git blob as an animated GIF; its dedicated inspection workflow must complete before visual conclusions are reported.

## 60 fps definition
The Blender scene must be animated and rendered at 60 fps (scene fps = 60 and frame sampling at that rate). Converting a 25 fps source with frame interpolation is not equivalent to authoring native 60 fps animation.
