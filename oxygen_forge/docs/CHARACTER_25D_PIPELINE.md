# OXYGEN Forge — 2.5D characters in 3D worlds

## Locked visual direction

OXYGEN Forge uses **2.5D cartoon characters composited into real 3D environments**.
Do not replace this with conventional full-3D humanoid characters or flat 2D
sprites. Characters retain the graphic, outlined, expressive visual language
of the references while using layered depth, shading and parallax to sit
naturally inside a 3D scene.

The supplied OXYGEN Hero image defines project identity:
- pale cyan head and cyan-blue skin shading;
- voluminous electric-blue/cyan layered hair;
- dark expressive brows, blue half-lidded eyes and mischievous smirk;
- oversized black hoodie, purple trim and cyan drawstrings.

Reference videos define character scale, silhouette, hand/limb readability,
shot language and character/environment integration. Do not copy their designs.

## Rendering architecture

1. Character puppet: layered vector or textured meshes with explicit
   back-to-front depth, pivot points and per-layer parallax.
2. Articulation: root, hip, chest, neck, head, shoulders, elbows, wrists,
   hips, knees and ankles. Hands require palm, four fingers and an opposable
   thumb with individual controls.
3. Face: independent brows, eyelids, pupils and mouth/viseme controls. The
   canonical rig contract includes 18 expression states.
4. 3D world: Blender geometry for sets, props, floors, buildings, trees,
   furniture and practical lights. Characters receive/cast contact shadows,
   obey world scale and use camera-aware depth placement.
5. Integration: camera perspective, ground contact, occlusion, color
   temperature and shadow direction must agree between character and set.
6. Editorial: character shots and 2D/3D cutaways are identified in a shot
   manifest. Preserve native frame rates; convert to 60 fps deliberately.

## First deliverable: one approved hero

Only oxygen_hero is in scope for visual production now. Do not generate the
70-character library until the hero passes visual review.

Required evidence:
- front, side, back and three-quarter turnarounds;
- close-ups of face, layered hair, hand, wrist and clothing construction;
- neutral, confident, happy, angry, surprised, curious and talking poses;
- walk, wave, point and prop-interaction motion tests;
- one wide and one close shot inside a lit 3D environment;
- decoded render frames inspected at full resolution, not just a green CI run.

## Current implementation boundary

characters/rig25d.py provides a renderer-neutral validated rig specification
and safe visual-variant cloning. It is a data contract, not yet a finished
2.5D renderer or approved character model. The next gate is implementing the
layered puppet renderer and connecting its transforms to the Blender 3D
scene/camera, then producing and inspecting the evidence above. Existing
Blender full-3D character tools remain experimental and are not the target
2.5D style.
