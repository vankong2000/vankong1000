# OXYGEN Forge production timeline

The edit decision list is a portable JSON document that can describe a mixed
2D/3D edit with voice-over, music, effects and subtitle assets. It is separate
from the original Canvas 2D renderer and the Blender scene builder: both can
produce media that is then assembled by the timeline layer.

## Minimal example

```json
{
  "fps": 60,
  "resolution": [1920, 1080],
  "clips": [
    {"id":"opening-3d","kind":"video","source":"renders/opening.mp4","start":0,"duration":5,"layer":0},
    {"id":"2d-overlay","kind":"video","source":"renders/diagram.mp4","start":1.2,"duration":2.5,"layer":1},
    {"id":"narration","kind":"voiceover","source":"audio/voice.wav","start":0,"duration":5,"gain":1.0},
    {"id":"score","kind":"music","source":"audio/music.wav","start":0,"duration":5,"gain":0.16},
    {"id":"impact","kind":"sfx","source":"audio/impact.wav","start":2.1,"duration":0.8,"gain":0.75}
  ]
}
```

Validate the edit and write a render-plan report:

```bash
oxygen-forge timeline-validate projects/episode/timeline.json --report projects/episode/timeline-report.json
```

The current exporter builds an FFmpeg filter graph for video/image layers and
audio/voice-over/music/SFX tracks, targeting 60 fps and Full HD by default.
Subtitle entries are burned into the final video with FFmpeg's subtitles filter.
Their `start` and `duration` fields control when captions appear. Keep the SRT
path relative to `--base-dir`.

To execute the edit and create a master file:

```bash
oxygen-forge timeline-render projects/episode/timeline.json \\
  --base-dir projects/episode --out projects/episode/renders/episode.mp4
```

The timeline renderer composites lower-numbered video layers first, overlays
higher-numbered layers, mixes narration/music/SFX with per-clip gain and delay,
and burns timed SRT tracks above the picture. The FFmpeg executable must include
the subtitles/libass filter for SRT burn-in.

## Blender motion library

`oxygen_forge.animation.motion_library.build_motion` provides deterministic
procedural actions: idle, walk, run, jump, sit, talk, react, point and wave.
Set `motion`, `motion_cycles` and `motion_intensity` in
`performance.json` to select a motion when using the Blender scene builder.
Motion clips are keyframed at the scene frame rate. Character-specific retargeting,
foot locking, contact solving and animation blending remain separate follow-up
systems; the current library is a procedural blocking layer, not a replacement
for hand-authored acting.


## Camera blocking

The Blender performance file accepts `camera_move` values: `push_in`,
`pull_back`, `orbit`, `static`, `reveal`, `crane`, `pan_left`,
`pan_right`, `closeup`, `wide`, `over_shoulder`, and `dolly_zoom`.
The camera helper creates focus tracking and depth-of-field settings. These are
single-camera blocking moves; multi-camera editorial shot cutting and
character-aware framing are still future work.


## Character variants

Blender projects can override a selected preset without editing the shared library.
Add a `character_overrides` object to `project.json`; supported fields are
`name`, `age_group` (`child`, `teen`, `adult`, `elderly`), `presentation`
(`neutral`, `feminine`, `masculine`), `hair`, `outfit`, `colors` and
`proportions`. Example:

```json
{
  "character_overrides": {
    "name": "Young Inventor",
    "age_group": "child",
    "presentation": "neutral",
    "hair": "curly",
    "outfit": "jacket",
    "colors": {"hair": "#5B3B2A", "clothes": "#E1A52D"}
  }
}
```

The override is copied from the base preset and does not mutate the shared
70-character library. Explicit proportions and colors override age defaults.


## Multi-character cast staging

A Blender `project.json` may include a `cast` array. Each member selects a
library `character_id`, a local `location`, optional `rotation_z`, a
`character_overrides`/`overrides` object, and optional per-character
`performance` settings. Example:

```json
{
  "cast": [
    {"character_id": "oxygen_hero", "location": [-0.85, 0, 0]},
    {"character_id": "oxygen_milo_02", "location": [0.85, 0, 0],
     "rotation_z": 0.12,
     "overrides": {"age_group": "teen", "hair": "curly"},
     "performance": {"body_style": "talk"}}
  ]
}
```

Each cast member gets its own armature, IK/FK controls, mesh weights, face
cues and body action. The camera target can be set in `performance.json` using
`camera_target`. The current scene builder stages a cast in one shared set and
uses one shared camera; per-character camera cuts and contact-aware blocking
are not yet automatic.
