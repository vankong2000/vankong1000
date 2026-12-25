# OXYGEN Forge — Three.js Studio

A browser-based realtime 3D scene and character preview/editor. It complements (does not replace) the Blender production renderer and the original 2D engine.

## Run
```bash
cd frontend/threejs
npm install
npm run dev
```
Open the local Vite URL. Production build: `npm run build`.

## Included
- Three.js realtime viewport with orbit/pan/zoom, shadows, grid and selectable characters.
- Procedural stylized 3D stick-cartoon characters with articulated-looking shoulders, elbows, wrists, hands, hips, knees and feet.
- Hero, child, teen and elderly starting profiles; editable body/hair/outfit colors, hair styles and scale.
- Studio, sunset, night and classroom lighting presets.
- Idle, walk, run and wave preview motion.
- Scene JSON save and GLB export via GLTFExporter.

## Architecture boundary
Three.js owns interactive editing and preview. Blender remains the authoritative rigging, animation and final-render backend; FFmpeg remains the finishing/muxing stage. The editor currently exports a static GLB scene and a lightweight scene JSON; it does not yet round-trip Blender armature actions, skin weights, facial rigs, or production timeline data.
