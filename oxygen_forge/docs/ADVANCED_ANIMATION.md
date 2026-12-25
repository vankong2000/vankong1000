# OXYGEN Forge advanced performance

The Blender runtime now augments the generated character with articulated limb chains,
IK target empties, body acting tracks, facial expression keys and a phoneme/viseme cue
timeline. The face system animates brows, eye aperture and mouth geometry controls.
Viseme cues are authored in `performance.json` under `cues`, with frame, expression
and viseme values. Available visemes: rest/A/E/O/U/M/B/P/F/L.

Project-level optional `performance.json` selects body_style, camera_move,
environment and lighting. Environment presets: studio, sunset_city, science_lab,
desert, forest, space. Lighting presets: cinematic, softbox, dramatic.

Character presets live in `assets/characters/library.json`; environment presets in
`assets/environments/library.json`. Character JSON remains editable per project.
The generated rig is a procedural humanoid rig with IK controls, not a replacement
for hand-authored animator rigs or motion-capture cleanup. Lip sync is cue-driven
viseme animation; audio-to-phoneme alignment can be generated with Rhubarb Lip Sync: place its JSON output at audio/rhubarb.json and the Blender scene builder imports it into the 60-fps viseme timeline. The executable is an optional external dependency and is not bundled.
