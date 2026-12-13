# 029 The Prom Photo — Milo Story Cards plan (prompted 13 Dec 2026)

Lesson (word for word): The Prom Photo: Everyone looks a little awkward, and that's exactly why it's beautiful. You don't have to be polished to be worth remembering.

Story: Milo finds a grown-up's old prom photo on a bedroom dresser, giggles at it, copies the stiff pose in the mirror, a grown-up's hand sets the photo lovingly back in its place, and a goofy new photo of Milo ends up framed right beside it.
Evening lamp light, deep warm brown wall, no backpack. The prom photo itself is always seen from the back, at an angle or behind a warm glare (no faces of other people).

## Step 1: master prompt (paste first, with `brand/character/milo_reference_3d.png` attached)
```
Use the attached image as the exact character reference for Milo. Keep him identical in every image I ask for next.

MILO: a small gentle child with a big round smooth bald head and ONE single small dark-brown curl of hair on top, large dark glossy eyes with tiny highlights, soft rosy cheeks, tiny nose, small ears, a gentle small smile. Thick hand-knitted mustard-amber scarf with fringe, navy fleece zip jacket with ONE small gold star on the left chest, cream knit sweater under it, charcoal trousers, navy sneakers with cream soles. No backpack in these scenes.

STYLE for every image: soft 3D clay-and-felt render, warm evening lamp light in a cosy bedroom, shallow depth of field, midnight navy and warm amber palette, light film grain, cosy, nostalgic, hopeful.

FRAMING RULES (very important, apply to every image):
- Vertical 9:16 (1080x1920).
- The TOP 40% of the frame is a calm, plain, DARK wall in deep warm brown, darker than the rest of the picture, with no objects, no lights, no pictures and no windows in it, because words are added there later. Never a light or peach wall: cream text must stay crisp.
- Milo and every important object stay between 42% and 80% of the frame height measured from the top. His feet and anything important end by 80%. The bottom 20% is only calm floor, nothing important. No tall object (lamp, mirror, wardrobe, shelf) may rise above 38% of the frame height: the dresser is low and wide, the mirror is small and round and stands low on the dresser.
- Milo's face is clearly visible and well lit by the warm lamp. Other people are never shown with faces: only from behind or as a hand. The people inside the old prom photo are never readable: the photo is seen from the back, at a steep angle, or behind a soft warm glare on the glass.
- No text, letters, numbers, signs or logos anywhere.

Reply "ready" and wait for my scene.
```

## Step 2: one scene at a time
1. `Scene 1: a cosy bedroom in the evening, a low wide wooden dresser with a small warm table lamp, a small framed photo standing on it (its picture hidden by a soft warm glare on the glass), a dried pink wrist corsage lying beside it. Milo stands on tiptoe at the dresser, three-quarter view facing us, looking at the frame with a curious, wistful little smile, face clearly visible and lit by the lamp.`
2. `Scene 2: Milo sitting on the edge of a bed, holding the small framed photo in both hands with its back toward us (we never see the picture), giggling with his eyes scrunched and a hand over his mouth, face clearly visible. The lamp glows on the low dresser beside him.`
3. `Scene 3: Milo standing on a little stool in front of a small round mirror that stands low on the dresser, copying a stiff, formal photo pose: back very straight, a too-big navy bow tie on his collar, his single curl fluffed up big, a funny crooked grin. We see Milo's face directly, three-quarter view, plus his reflection in the small mirror.`
4. `Scene 4: a grown-up's hand and forearm only (no face, cosy cardigan sleeve) gently setting the small framed photo back in its place on the dresser and tucking the dried corsage beside it, with care. Milo stands next to the dresser watching with a soft, surprised smile, face clearly visible, the lamp glowing warm.`
5. `Scene 5: the low dresser in warm lamp light: the old framed photo (seen at an angle, glare on the glass) and right beside it a NEW small frame with a photo of Milo in his too-big bow tie, crooked grin and fluffed-up curl. Milo stands beside the dresser, looking at the two frames side by side with a proud, happy, gentle smile, face clearly visible. Upper 40% stays a plain dark warm-brown wall.`

If Milo drifts (curl, scarf or star missing or on the wrong side), re-attach the sheet and add "Keep Milo exactly as the sheet". Upload the five images here in order.

## On-screen text (spec_cards.json; re-broken 13 Dec 2026 after the build because Milo's curl reaches about 30 % of the frame in these images)
1. Remember that old / prom photo,
2. everyone so stiff, / trying too hard,
3. the crooked smiles, (fy 0)
4. kept for years? (fy 0)
5. A little awkward. / *Still worth* / *remembering.* (amber payoff, fy 0). Still touches Milo's curl: needs a new card 5 image.

## Narration (Bella, timings checked 13 Dec 2026, 44 words, ends 19.23 s)
- card 1 (0.47–2.51): Hey... do you remember that one photo?
- card 2 (3.82–6.74): Everybody standing so stiff... trying so hard.
- card 3 (7.38–9.55): The big hair... that crooked little smile.
- card 4 (10.97–13.34): And someone kept it right there. For years.
- card 5 (14.58–17.07): A little awkward... and still worth remembering.
- card 5 (17.52–19.23): You don't have to be polished for that.

Next: save the owner's images as `src_card1..5.png`, `python3 tools/prep_cards.py reels/029_prom-photo`, then `python3 tools/build_story_reel.py reels/029_prom-photo`.
