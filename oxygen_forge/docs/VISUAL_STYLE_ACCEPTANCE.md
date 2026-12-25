# Visual style acceptance

The OXYGEN identity stays cyan; reference videos guide the 3D construction, silhouette,
expressive face, articulated hands, clothing detail, set dressing, lighting and acting.
Reference characters and their pale body palettes are not copied.

The preset library contains 70 independently parameterized character entries. Each
project can select a preset by setting `character_id` in `project.json`, or customize
`assets/characters/hero.json` directly.

Acceptance is not granted by metadata alone. Review rendered front/side/three-quarter
turnarounds, a close-up of both hands, evaluated mesh deformation under poses, a
six-character motion test, and the final video. A basic IK skeleton and rigidly
attached parts are not equivalent to deformation skinning; the current generated
limb rig provides poseable IK/FK anchors and articulated finger controls, while
weighted deformation and motion-capture cleanup remain future rig-quality gates.
