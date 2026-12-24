# Character and prop checks • V3

For a new cut, start with contact poses, then mark blink, glance, brow lift, smile release, consonant closure and answer separately. Check both mouth corners and the moving highlight in each eye. Test at full speed with speech, at quarter speed, then muted. Keep only movements supported by the line or action. Match the light and the focal plane of the shot.

## Controls and reference observations

The independent [V3 drawing code](../details.js) uses a 1200 × 675 design grid inside plane(). Exporting at 1920 × 1080 multiplies these values by 1.6. Frame numbers in this table are zero based within each scene. [Settings](../settings.js) can be edited or supplied via the render command. The source is never required for the renderer.

|Scene|Inspect at full size|Edit and retest|
|---|---|---|
|speed|Follow the tip of the lowest digit through the push. A matching dial alone can hide a displaced thumb. At frame 0 the bottom is near y=594, at frame 35 near y=618. Check the inner palm edge independently.|fingerStroke is 6.5 in design units and the inner crease is 3.3. Inspect the finger() paths at 0, 16 and 35. watchX and watchY use the outer 960 × 540 grid.|
|verdict, 0–11|At 0 lids are nearly shut. At 1 the two eye glints appear. The mouth stays narrow through 4, opens at 5 and shows tongue at 7. The headband, brows and lids must remain separate. Test before, during and after the blink.|coachFine and speaking place features independently. browLift is positive upward. Use small increments of 1–3. Keep the band above the eyes. Change coachClock independently of the rank results.|
|verdict, 12–33|Two times occupy separate rows. A short final unit sits on each baseline. Check punctuation, digit shapes and the red ordinal.|times accepts two strings. rankFine also renders separately as rank.|
|verdict, 34–61|The smile closes during 34–41, head travel starts at 43, mouth opens again at 48, narrows around 54–57 and opens at 58. The upper silhouette turns with the head. The runner's raised screen-right edge at entry changes to the lower edge on exit. Preserve lock order and temple shading.|runnerFine places brows above both lids. runnerHair controls clumps, edge, slant and streaks. headTravel changes the horizontal distance with the face attached. Check shoulder overlap at 48–49. hairTint controls the fill.|
|bottle|The leader jumps to the edge at 72, before the second answer at 75. The leader tracks inward during 84–96. Keep the translation card fixed while the label rotates underneath it.|change shifts these cues. Edit language, product and answers. Check Japanese glyphs and update the source-language copy in bottleFine when replacing the prop.|
|grip|The sleeve should keep volume when the hand moves. Frame 18 is the stop. The return moves away after 30. Check the bevel, leather stitches, fingernail highlight, creases and the cast shadow at contact.|knit draws the side seam, ribs, cream liner and underside. cuffDark sets the falloff. wristWatch draws 10 major ticks. fingerContact shifts the press, hand response and stop together. Keep near 18. finish is the final decimal value.|

## Depth and reuse

* On a bent sleeve, carry both white stripes around the elbow and preserve the darker underside. Place the collar behind the cord, clasp, clock and metal whistle. Check silhouette overlaps before colour. coachTop and coachShade control the two principal greens. Adjust the midtone fills in coachBody when changing hue.
* In fieldFine, check distant hills, roof ends, shaded walls, glass mullions and highlights, fence rhythm, irregular tree crowns, grass grain and lane curvature at different depths. Use a fixed grain seed to avoid shimmering. Keep outlines on the foreground subject stronger than the distant geometry.
* The source measurements in [timing.js](../timing.js) contain boxes for eye and mouth shapes, brows, head extents and point or angle estimates. They contain no picture layers. The finger uses the measured vertical path with explicit entry and exit keys. The watch hand uses a fitted angular speed. Re-key for new acting, including the mouth and gaze. Do not assume the same frame numbers fit another dialogue.
* A frame check must include the worst crop and the full composition. Report actual source range and which comparison holds repeat an endpoint. Watch for a wrong hair direction, changing stroke width, misplaced catchlights or a rigid mouth even when the average error improves.

Run from the skill folder with the dependencies in [Workshop](Workshop.md).

~~~sh
python3 scripts/render.py verdict --edit '{"coachClock":"48.20","browLift":2,"hairTint":"#322640"}' --out alternate
python3 scripts/render.py grip --edit '{"cuffDark":"#25142d","finish":4.1}' --out alternate
~~~
