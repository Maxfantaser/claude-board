# Video standard: short vertical documentary / explainer series made with code (Reels, TikTok, Shorts).
Board verdicts cite these item numbers (V-xx); APPROVED only when every item in the reviewer's area passes.
Edit freely - this is YOUR standard. Line format: `- [V-xx] (auto|manual) text`; (auto) items can be measured by a script.

Goal: not "better than last time" but the level of the best reference videos in your format.
Default frame: 1080x1920. Safe zones below are for Instagram Reels; adjust for your platform.

## Format and technical
- [V-01] (auto) Part length within your target (e.g. 60-100 s per part; set your own numbers)
- [V-02] (auto) 1080x1920, H.264, CRF 16-18, yuv420p, bt709, 30 fps, AAC audio; no banding in dark gradients
- [V-03] (auto) Loudness -14 LUFS (+-0.5), true peak at most -1 dBTP
- [V-04] (auto) Average frame luminance at least 60/255; near-black pixels at most 35 % of the frame
- [V-05] (auto) Frame 0 neither blown out nor black (luminance 12-170), motion within the first 0.5 s

## Rhythm and motion
- [V-06] (auto) Near-static seconds at most 10 % of the part; the picture visibly updates in at least 55 % of seconds
- [V-07] (auto) No eventless gaps longer than 4 s in the first 20 s, or 6 s after that
- [V-08] (manual) Camera always moving; a new event in frame at least every 2 s (average 1.5-1.8 s); one background at most 5 s with 2-3 depth layers
- [V-09] (auto) No more than two shots in a row with the same camera move; shot scale changes at least every 6 s
- [V-10] (manual) No glitch looks (RGB split, band shifts, constant shake); a camera jolt only on 1-2 impact moments per part
- [V-11] (manual) Picture type changes every 8-12 s (scene -> infographic -> document/map); each generic line gets a concrete answer shot within 3-5 s
- [V-12] (manual) Every shot has a living layer; 2.5D parallax shift at most 2 % (larger moves via separate layers); faces never stretched

## Story
- [V-13] (manual) A mystery by second 15 that the part does not answer; a fact flipping the previous one every 8-12 s
- [V-14] (manual) Every line has its own concrete image and lands on an impact word; cards and icons sit on top of a scene, never replace it
- [V-15] (manual) Every line matches what is on screen: name, gender, count, age, place; whoever is named is in frame
- [V-16] (manual) Only verified facts; disputed points attributed in the voice; no invented dialogue for real people
- [V-17] (manual) Openers of later parts are a stake or loss with a number, not a date; each part's caption first line is understandable without the other parts

## Images
- [V-18] (manual) One visual world per series (style passport: light, palette, grain, era); weather and time of day match sources
- [V-19] (manual) Each image accepted one by one at full size and by zoomed quarters (meaning, anatomy, faces, era, artefacts, style) - contact sheets are not acceptance; regenerated image = new acceptance
- [V-20] (manual) Anatomy correct: two arms/legs on the right sides, five fingers, joints bend correctly, poses bear weight; no merged or identical faces in crowds
- [V-21] (manual) No anachronisms; vehicles, uniforms, equipment match a photo reference; doubt = regenerate
- [V-22] (manual) No text, logos or watermarks inside generated images; all text set in code
- [V-23] (auto) Every image used once per series (no repeats or near-duplicates, except a deliberate next-part preview)
- [V-24] (manual) Maps follow real terrain and real coordinates; documents and banknotes in frame are real samples, readable from the first frame of the shot
- [V-25] (manual) Hero's wardrobe follows the scene (same within a scene, changes between scenes)

## Text on screen
- [V-26] (manual) Subtitles about 54 px with outline, at most 2 lines of about 28 characters, chunked by real voice timing
- [V-27] (manual) Any text at least 30 px, main text at least 54 px; at most three text elements in frame, never overlapping
- [V-28] (manual) No text in platform UI zones (Reels: top 0-220, bottom 1500-1920, right x > 950 at y 1080-1680)
- [V-29] (auto) Text appears whole and holds: no word-by-word flicker, no lines under 0.7 s, no text cut by an edit
- [V-30] (manual) Labels and callouts land within 0.3 s of their word, sit on the named object, stay attached as the camera moves, never cover faces or heads
- [V-31] (auto) Infographics fade out before the cut and never spill into the next shot; infographics only where the voice explains a process, number, date or time
- [V-32] (manual) Counter (if used): solid plate, digits at least 120 px, changes at least 4 times per part, shows the value that belongs to the current shot

## Sound
- [V-33] (manual) Voice: high-pass about 95 Hz, presence 1.5-3 kHz, gentle compression; voice audible at least 90 % of the time, gaps 0.25-0.4 s
- [V-34] (auto) No more than two silent gaps over 1 s per part; no dropouts, sudden dips or clipped breaths
- [V-35] (manual) Accents are real recordings matching the picture, 3-4 per part, 0.05-0.15 s after the word, never over a word, never louder than the voice
- [V-36] (manual) Music bed 18-24 dB under the voice and ducked; no whine or hum (no constant tonal line in the spectrum)
- [V-37] (manual) Sound starts 0.25-0.4 s before the first word; the part ends with a smooth fade of about 2.5 s, never a hard cut or a drop to silence before the next-part preview

## Opening and ending
- [V-38] (manual) From frame 0: moving picture and sound; first word at 0.25-0.4 s; later parts open on a new action, not a recap
- [V-39] (manual) Non-final parts end with 7-9 s over a live scene previewing the next part; the final part ends on this story with no teaser for another; no "like/comment" calls or ad tail
- [V-40] (manual) Multi-part: each part shows its own part number for the whole part, not covered by other text
- [V-41] (manual) Cover: if split across grid tiles, no seams or cut faces at tile borders, each tile holds its own meaning, no text in the platform's grid overlay zones

## Honesty, rights, acceptance
- [V-42] (manual) No gore, bodies or blood; no recognisable faces of the dead without clearance; living public figures who are not the hero shown with an invented face unless rights are clear; no fake archive stamps or agency logos
- [V-43] (manual) Every third-party photo, music track, sound and map is commercially licensed and recorded in a licences file (source, licence, link)
- [V-44] (manual) Platform AI-content disclosure rules followed where they apply
- [V-45] (manual) Final acceptance: each final part watched in full at normal speed with sound and muted on a phone; file version, reviewer and timecoded notes recorded; first 5 s also checked frame by frame
