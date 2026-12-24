# Direction book • decide from the meaning

## Evidence shelf

These notes come from a private frame-by-frame study of three what-if stories in the TOI TOI style, each in French and English, zero-based at 25 fps. The original videos, their frames and their dialogue belong to their creators and are not in this repo. What is here is measured timing with no words.

|Story|Window timing, full runtime|What the columns hold|
|---|---|---|
|Speed|[speed.csv](timing/speed.csv)|start, end and length of each picture window in seconds|
|Language|[language.csv](timing/language.csv)|fr_words and en_words, how many words sit on that window|
|Grandma|[grandma.csv](timing/grandma.csv)|fr_stress_at and en_stress_at, estimated time of the stressed word|

An empty cell means nothing was detected. Pictures of the look, rendered by this skill's own code, are in [frames](frames/) and [sheets](sheets/).

## Observed • what survives translation

- **Speed** opens with a crowd. Crisp scarlet and white lanes pull into depth. Red rival has a squared dark haircut, blue protagonist a near-white round head, heavy indigo brows, small mouth and shaded hoodie. A green coach stays distinguishable even in the overhead geography. 3.36–4.80 s, locked wrist reads 500 km/h. Number starts near 4.00 FR and 3.84 EN. A cut before the number gives the eye 16 or 12 frames to locate the face of the watch. Let the units run into the race. 7.56–10.76 overhead is longer than the surrounding singles because both racers must be comparable. At 26.40 a side-by-side factual correction fits in 22 frames. At 27.28 the rival loses his smile. Much later the slower bike lesson and a family member's watch change the meaning of speed.
- **Language** opens above seat backs. Warm whites, apricot seatmates, navy attendants, one electric blue passenger. 7.44–9.92 is a quote across two angles. “Il est mignon” places the judgement before identification. “That boy in the blue hoodie is cute” delays cute to about 9.36. The French panel survives. Eyes drop at 9.92. The wide confirms one blue jacket. Later the face turns pink then red, the juice keeps pouring past full, and speech can stop explaining the embarrassment. 42.88–48.16 is an unusually long single object insert. Its own translation, pointer and moving print carry the cuts internally. At the end the same drink spills again, now on the protagonist.
- **Grandma** starts with a hand in negative space, moves to glasses and back to the hand. Room geography waits until 5.40. Warm backlit nursery, pale lilac skin shadows, burgundy knit, gold watch and blue swaddle. 9.08–12.40 fingers close. At 12.40 a vertical phone reframes an affectionate moment. 17.32 Grandma looks down. 19.96–22.32 the display quietly turns the same action into a test. Around 701–706 a notebook repeats 3,5 s and 4 s. At the well the apparent strength of one character sets up a different family member.
- **Limits** • three unique stories, six complete mixes, only FR and EN. No evidence identifying voice vendor, authoring software, global dub count or other translations. Speed has 614 aligned shot starts despite bitstream differences. Other pairs share an identical video bitstream. The supplied French SRT is for Grandma and has overlapping cues. No auto translation of embedded French was observed in these examples.

## Inferred editing choices • apply conditionally

|Speech → intended realisation|Picture, placement and layers|Timing, sound → exit|New line / avoid / controls|Evidence|
|---|---|---|---|---|
|Impossible premise → spot the exception|Repeated figures or seats behind one blue subject, separate near occluders|Drift from wide to face in the question, lift on ability, cut to its tool|“What if only you could hear the snow?” Isolate a listener. Skip a crowd if a fingertip carries the mystery. Set hero, pan, focal group.|Speed 0–3.36, Language 0–5.44. Grandma opens tight.|
|Choice becomes binding → read one state|Bright warm field, horizontal arm, indigo dial, lock above digits, units underneath|Lead the number roughly half a second, ease a modest push, light transient under stress → show consequence|“You have six seconds.” Make the dial read 6 s. Avoid instrument without story logic. Set speed, units, watchX/Y, push.|Speed 3.36–4.80. Grandma uses an analogue timer instead.|
|Two people claim a win → disprove with comparison|Overhead first for routes. Two rows on one prop for results. Colour the rank, keep time dark.|Allow one traversal, then short stable score, sparse audio → face reaction|“The tortoise was second.” Show one other time. Skip a table if order is immaterial. Set times, margin and rank colour.|Speed 7.56 and 26.40, Grandma 435–438 has counts over field.|
|Misheard or translated phrase → source and meaning differ|Attach dotted line to relevant ink. Fixed answer box over negative space. Keep reaction clear.|Replace the whole line, hold through syntax inversion, tiny pop only when useful → eyes or hand|“The label says tomorrow.” Front label changes meaning on back. No panel for ordinary narration. Set answers, language, product, change.|Language 7.44, 16.48, 42.88. Topic-specific.|
|Someone realises → audience reads the face|Brows and mouth change in close-up, tint moves on the face while hair and clothing remain stable|Give the look a few frames after evidence. Thin the music → consequence|“You were on speaker.” Let eyes shift first. Skip blushing for fear. Set expression, head angle, tint.|Speed 27.28–28.40, Language 18.80–24.08. Grandma keeps a restrained gaze at 18 s.|
|Ordinary touch has hidden value → rediscover clue|Separate foreground finger, readout, wrist, cuff, blurred surroundings. Keep contact legible.|Advance tenths, stop, let voice trail down, hold → repeat gesture|“That handshake lasted four seconds.” Use a timer only if duration matters. Set finish, tick frames and approach.|Grandma 9.08, 19.96, 22.32. Speed uses fixed rank instead.|
|A reversal deserves a callback → cause and effect connect|Return to the same silhouette and framing, change owner, outcome or scale|Echo first action once, allow final line to land before music resolves|“This time, the umbrella asks for shelter.” Repeat the tilt onto its owner. Avoid copying the first shot without a change. Set owner, angle, ending hold.|Speed 933–944, Language 903–916, Grandma 1177–1198. See the timing CSVs.|

## Voice room • suggested takes, not cloned settings

Start with a licensed, naturally conversational voice for each language. Speak to one listener. Record narrator, quoted reply and underplayed reaction as separate takes when useful. No external synthesis was used on these references. Tags below are proposed delivery cues for [Eleven v3/v4 audio tags](https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-do-audio-tags-work-with-eleven-v3-and-v4). Use punctuation and line breaks to shape a breath, then measure the result. See the [prompting guide](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices). Do not infer a precise emotion or set pitch mechanically from mixed audio.

|Timing|FR emphasis estimate|EN emphasis estimate|Read direction for a new take|
|---|---|---|---|
|Speed 0–5.4|pouvais 0.56, vitesse 1.36, 500 at 4.00|pick 0.72, speed 1.20, 500 at 3.84|Curious rise then settle on morning. Reset on Today. Make the number taller and brighter, hurry through units.|
|Speed 14.92–16.56|52 at 15.44|52 at 15.44|Hit the delay once, then carry on as if normal.|
|Speed 26.4–28.4|deuxième 27.03, qui 28.15|second 26.65, who 27.93|Let the official hesitate on the name. Pivot to a smaller, higher question. No announcer voice.|
|Language 7.44–9.92|mignon 8.00, bleu 9.36|boy 8.16, hoodie 8.80, cute 9.36|Warm aside. In English keep air for the judgement at the very end.|
|Language 43–48.5|petits 44.17, même 46.49, poubelle 47.05, bouchon 48.01|IN 45.19, even 46.39, bin 46.87, cap 47.35|Quick disbelief on tiny print. Reset then land on the absurdly specific detail.|
|Grandma 9–15|serres 11.76, mignon 13.84|squeeze then adorable|Intimate, then a recognisably different family coo. Do not shout.|
|Grandma 19.96–24.60|trois 20.56, demie 21.44|three 20.32, half 20.96|Lower, almost private count. FR lengthens the fraction, EN puts it before units. Then a brisk left-hand command.|

A fresh matched pair for a human or synthesiser, not a translation of the reference.

**FR**  
[curious] Et si tu pouvais arrêter la pluie ?  
Tu touches ta montre. Chaque goutte… se fige.  
[whispers] Sauf une.  
Attends… pourquoi elle est ROSE ?  
[mischievously] Ah. Ta glace à la fraise.

**EN**  
[curious] What if you could pause the rain?  
You tap your watch. Every single drop… freezes.  
[whispers] Except one.  
Wait. Why is it PINK?  
[mischievously] Oh. Your strawberry ice cream.

For additional languages, log picture-in, contact, last readable frame, words and real recording length per take. Translate function and punchline first. If an adjective moves to the end, keep the reveal readable across the phrase. Shorten filler or split at a breath before stretching speech. A joke that needs translated ink warrants a localised prop while retaining the same pointer target. Check numerals, decimal separator, script shaping and line fit in the rendered language. No Hindi glyph fit was tested here.

## Music and sound

**Heard in samples** • Speed has a buoyant short-note motif, quick air and bright tiny accents. Around 23–28 s the coach and reply have room, then notes return. Language opens with light pitched notes and cabin air. Cart and pouring support the blush. A tiny pop near 46 s supports the extra fact. Grandma has soft, spacious piano-like notes, domestic air and a quieter pocket over the count. A more playful cue returns near 25 s. No master stems, track titles or exact fader automation confirmed.

**Replacement test** • Use a restrained short pluck on the reveal, a dry tick on physical contact, a falling glide on the stray droplet and a short two-note answer at the end. In the proof, music level falls during voice clips and the exception gets a gap. These are fresh choices. Solo the voice, then listen at low volume with the mix. A cue that obscures the end consonant should soften or move into the gap.
