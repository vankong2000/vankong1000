# OXYGEN Forge — production completion gates

A green CI run is necessary, never sufficient, for visual approval.

## Technical status and limits

- Skin deformation: neighboring-bone normalized weights are available through the smooth-weight pass. This is not artist-authored topology, corrective shape keys, or muscle simulation. Shoulders, elbows, hips, and knees still require deformation review.
- Automatic dialogue alignment: optional Faster-Whisper transcription creates a local transcript; Rhubarb aligns mouth-shape cues to audio. This is automatic transcription plus mouth-shape alignment, not a universal phoneme recognizer.
- Character library: 70 entries remain parameterized procedural presets, not 70 separately sculpted, rigged, approved character assets.
- Full episode render: the default timeline is 10,800 frames at 60 fps. A short CI sample does not prove full-duration rendering. Acceptance requires the complete encoded file and full-duration media QC.
- Reference approval: فيديو مرجعي21 requires human side-by-side review of frames, motion, lighting, silhouette, and final video. CI cannot grant this approval.

## Release checklist

1. Run Python and Blender integration tests.
2. Render a deformation test through shoulder/elbow/hip/knee extremes and inspect frames.
3. Run automatic transcription + Rhubarb on real dialogue and review transcript and cue timing.
4. Generate a contact sheet for all 70 presets and inspect duplicates, clipping, and rigs.
5. Render all 10,800 frames at 1920x1080/60fps, encode, and inspect complete-duration QC and audio sync.
6. Compare shots with the approved reference and record human sign-off.

No item is visually approved merely because code exists or CI passes.
