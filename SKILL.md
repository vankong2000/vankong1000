---
name: what-if-story-video
description: Plan, dub, animate and audit second-person what-if stories in the TOI TOI reference style. Use when the user asks for a "what if" story video, or for French or English narration, multilingual timing, expressive faceless characters, prop inserts, comic reversals and editable 25 fps Canvas scenes.
---

# What If story video

First say what the audience believes right now, and what in the next shot will change that idea. Then choose one physical action. Keep speech in the requested language. Explain edit decisions in the user's language.

1. Read [Direction](references/Direction.md) for the three different story profiles, voice cues, timings, evidence and exceptions. Look at the example [frames](references/frames/) and [sheets](references/sheets/). The [timing CSVs](references/timing/) give picture windows with French and English word counts and stress times. Windows were joined by word start, so read the neighbouring rows together. Treat ASR, OCR, pitch, cut and camera estimates as leads.
2. Lock narration first. For raw takes mark false starts, breaths, deliberate repeats and usable source ranges. Keep a source/edit time map. For a script write second-person question → tiny test → public misread → physical proof → exception → same object with a changed meaning. Use only the beats that earn their time. Do not import names, identities, account data or reference audio into new work.
3. For each clause record in/out frames, words, intended stressed syllable, visible copy, focus at entry and exit, camera, action, sound and next consequence. Label observation, inference and new choice separately. Keep cuts at semantic boundaries. Speaker can finish over the next image. Use one strong cue per reveal at most. A voice alone can carry the joke.
4. For a dub keep the picture anchors fixed. Rewrite the line naturally and budget breath before the twist. Compare onsets to the event in the target language. Watch both versions muted, then listen without picture. See the timing examples before moving a cut. Do not assume other languages behave the same.
5. Open [index.html](index.html) to preview the six scene options. Edit [settings.js](settings.js) and the V3 layers in [details.js](details.js) with measured feature positions in [timing.js](timing.js). For every new character or insert use the [detail and acting checks](references/Detail.md) before the first render and on the decoded result. [draw.js](draw.js) contains shared helpers and earlier versions. [rain.js](rain.js) contains the original proof. For render commands, parameter constraints, recovery and the full demo walkthrough see [Workshop](references/Workshop.md). Re-render a changed example and verify the decoded output. For new stories replace proof dialogue and art intentionally. The demo soundtrack stays tied to its 12-second script.
6. Deliver playable MP4, editable project, timing sheet, asset provenance, and unresolved mismatches. Check first and last frames, legibility, music under speech, click alignment, clipping and natural delivery. Use supplied material only in its authorised context. Keep work local unless external action is authorised.

**Next prompt**  
Use the what-if-story-video skill. Make a French cut and a natural English dub of this script. Decide the proof object and the payoff first, then give me word timing, voice direction, editable scenes and a checked MP4.
