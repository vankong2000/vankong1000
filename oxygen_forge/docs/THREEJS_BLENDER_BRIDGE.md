# Three.js Studio ↔ Blender production bridge

The Three.js Studio is the interactive scene authoring and preview surface. Blender remains the authoritative character rigging, animation and final render backend; the original Canvas 2D renderer remains available; FFmpeg assembles and encodes delivery media.

## Author in Three.js
From `frontend/threejs` run `npm install && npm run dev`. Use the inspector to edit character age profile, body/hair/outfit colors, hair style and scale; add/select characters; choose an environment and preview motion. Save a scene as `oxygen-forge-scene.json`. GLB export is available for static interchange into external 3D tools.

## Import the editable scene into OXYGEN Forge
```bash
oxygen-forge import-threejs oxygen-forge-scene.json --out projects/episode01 --fps 60 --frames 180
oxygen-forge validate projects/episode01
oxygen-forge render projects/episode01
```
The importer maps each character to the native preset/customizer system, converts Three.js Y-up positions to Blender Z-up, transfers age/hair/outfit/color/scale metadata, and writes native `project.json` and `performance.json`. Blender then builds native rigs and renders through the existing production runner.

## Interchange limits (current)
- JSON transfers editable character descriptors, transforms, cast membership and environment preset; it intentionally rebuilds native Blender characters instead of pretending that Three.js procedural meshes are Blender armatures.
- GLB export is a static geometry interchange, not an animation/skin-weight round trip.
- Per-character facial cue tracks, camera animation, constraints and Blender action curves are still authored/managed by the production backend; the current browser motion preview is not yet an animation bake.
- The native 2D renderer is retained as a separate source of 2D plates and the FFmpeg timeline can composite supported media.

## CI
GitHub Actions installs Node.js, installs the Three.js package and runs the Vite production build before running the Python, Blender, FFmpeg and 2D smoke checks.
