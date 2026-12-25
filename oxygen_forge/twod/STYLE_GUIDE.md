# OXYGEN Forge — 2D Cartoon Production Standard

**Production direction:** 2D cartoon. The Blender/Three.js 3D character route is not the default visual route for IF OXYGEN episodes.

## Approved visual identity
- Drawn 2D characters with clean, dark graphic outlines and smooth filled shapes.
- Large readable heads, compact torsos, articulated arms/legs, clear hands and feet.
- Expressive eyebrows, eyes and mouths; readable at both wide and close framing.
- Character acting is built from 2D poses, limb arcs, head tilts, squash/stretch used sparingly, and deliberate holds.
- Environments are illustrated 2D layers with foreground/midground/background parallax, props and readable staging.
- 1920×1080 delivery, 60 fps MP4. Existing hand-authored Canvas scenes are 25 fps source animation; the renderer uses FFmpeg motion-compensated interpolation for 60 fps delivery. This is a 60 fps delivery container, not a claim that the source drawings were authored at 60 unique poses per second.

## Main IF OXYGEN character — 2D adaptation
- Cyan/turquoise gradient face, dark graphic contour.
- Distinctive spiky cyan/blue hair silhouette.
- Dark charcoal hoodie.
- Dark expressive eyebrows and eyes; minimal mouth with multiple expressions.
- Keep the silhouette simple and recognizable; no 3D mesh shading or photoreal textures.

The current Canvas rain-story hero has been updated to this cyan-face / spiky-hair / dark-hoodie direction. It is the first 2D adaptation pass, not yet a final approved turnaround sheet.

## Production backend
- The original editable Canvas artwork remains authoritative: `index.html`, `draw.js`, `rain.js`, `details.js`, `timing.js`, `settings.js`.
- Unified entry point: `oxygen-forge render-2d`.
- Available scenes: `speed`, `rank`, `bottle`, `grip`, `rain`, `verdict`, `all`.
- FFmpeg interpolates the 25 fps source frames to the requested output fps (default 60).
- Keep the Blender route available as a separate experimental backend; do not let it silently replace the 2D episode pipeline.

## Acceptance gates
1. Every render must produce non-empty MP4 files.
2. ffprobe must confirm 1920×1080 and 60/1 fps for delivery renders.
3. Review actual extracted frames at the beginning, middle and end of every scene.
4. Review the main character from front, side and three-quarter angles as drawn 2D turnarounds.
5. Check facial readability, hand poses, outline consistency, background separation and camera framing.
6. A passing CI run proves technical output only. Human visual review is still required before calling an episode production-ready.
