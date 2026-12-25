# Architecture

OXYGEN Forge is a hybrid production system with two render backends and one shared editorial/QC layer.

- **2D Canvas backend:** the original `index.html`, `draw.js`, `rain.js`, `details.js`, `timing.js`, `settings.js`, and `scripts/render.py` remain the source of truth for the six original 2D scenes. The Python adapter in `oxygen_forge/twod/renderer.py` exposes them through the unified CLI.
- **3D Blender backend:** project/story data, procedural character and environment libraries, rigging, facial cues, camera, and frame rendering.
- **Shared production layer:** project manifests, frame-based timing, audio, subtitles, FFmpeg delivery, reports, and quality-control gates.

The renderers retain their native frame rates (the original Canvas system is 25 fps; the Blender project template defaults to 60 fps). Conversion must be explicit at an editorial boundary. The adapter makes 2D rendering available through OXYGEN Forge; it does not yet claim a fully automatic mixed 2D/3D timeline editor. See [HYBRID_2D_3D.md](HYBRID_2D_3D.md) for commands and gates.
