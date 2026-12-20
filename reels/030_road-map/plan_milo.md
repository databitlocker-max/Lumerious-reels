# 030 The Road Map: Milo Story Cards plan (prompted 20 Dec 2026)

Lesson (word for word): The Road Map: The folded map never closes the way it came, but it still got you there. Plans can get messy and still lead you home.

Story: Milo sits in the passenger seat of a parked old car at a desert overlook at sunset, a big paper road map crumpled on his lap. He frowns at it, a grown-up's hand points a finger at the route, he crumple-folds it wrong and laughs, and at the end the little house with a porch light glows ahead.
Setting: golden desert sunset, deep warm brown wall, no backpack.

## Step 1: master prompt (paste first, with `brand/character/milo_reference_3d.png` attached; new Gemini chat)
```
Use the attached image as the exact character reference for Milo. Keep him identical in every image I ask for next.

MILO: a small gentle child with a big round smooth bald head and ONE single small dark-brown curl of hair on top, large dark glossy eyes with tiny highlights, soft rosy cheeks, tiny nose, small ears, a gentle small smile. Thick hand-knitted mustard-amber scarf with fringe, navy fleece zip jacket with ONE small gold star on the left chest, cream knit sweater under it, charcoal trousers, navy sneakers with cream soles. No backpack in these scenes.

STYLE for every image: soft 3D clay-and-felt render, warm golden desert sunset light through a car windshield, shallow depth of field, midnight navy and warm amber palette, light film grain, cosy, nostalgic, hopeful.

FRAMING RULES (very important, apply to every image):
- Vertical 9:16 (1080x1920).
- The TOP 40% of the frame is a calm, plain, DARK wall in deep warm brown (the dark car roof and dusk sky behind it, plain and unlit), darker than the rest of the picture, with no objects, no lights, no pictures and no windows in it, because words are added there later. Never a light or peach wall: cream text must stay crisp.
- Milo and every important object stay between 42% and 80% of the frame height measured from the top. His feet and anything important end by 80%. The bottom 20% is only calm floor, nothing important. No tall object may rise above 38% of the frame height: keep the car low: only the dashboard, the seat and the door edge show, and nothing rises above the dark upper band.
- Milo's face is clearly visible and well lit. Other people are never shown with faces: only from behind or as a hand.
- No text, letters, numbers, signs or logos anywhere.

Reply "ready" and wait for my scene.
```

## Step 2: one scene at a time
1. `Scene 1: the passenger seat of an old cream station wagon at golden hour, a big unfolded paper road map crumpled across the seat and spilling onto Milo's lap (no printed words or numbers on the map, only soft lines and colour patches), the desert glowing amber through the side window low in the frame. Milo sits looking down at the map with a wistful, curious little frown, face clearly visible and lit by the sunset.`
2. `Scene 2: close, same seat: Milo holds the crumpled map up in both hands, puzzled, head tilted, one eyebrow raised, the map bunched up and creased badly. A grown-up's hand and forearm only (plaid sleeve, no face) reaches in from the driver's side pointing at a winding route line on the map. Face clearly visible.`
3. `Scene 3: Milo tries to fold the map back and it springs open in a funny wrong shape, one corner poking up, a flap flopping over his shoulder, and he laughs with his eyes squeezed shut, face clearly visible, the desert light golden on his cheek.`
4. `Scene 4: a grown-up's hand only (plaid sleeve, no face) gently smoothing a crease in the map across Milo's lap and tucking one corner in, with care, while Milo watches with a soft, surprised smile, face clearly visible, warm sunset glow.`
5. `Scene 5: Milo sits in the passenger seat with the crumpled map resting in his lap, looking out through the windshield at a tiny cosy house with a glowing porch light far ahead on a quiet desert road at dusk, a calm warm hopeful smile, face three-quarter view and clearly visible. Upper 40% stays a plain dark warm-brown band.`

If Milo drifts (curl, scarf or star missing or on the wrong side), re-attach the sheet and add "Keep Milo exactly as the sheet". Upload the five images in order.

## On-screen text (spec_cards.json; `*` = amber payoff; 28 words)
1. Remember that map / that never folded / back right,
2. every wrong turn,
3. creased and crumpled,
4. and it still / got us there?
5. Plans get messy. / *Still they lead* / *you home.*

## Narration (Bella; 43 spoken words; timings still to be checked by the build)
- card 1: Hey... do you remember that old road map?
- card 2: All creased up... stuffed down in the seat.
- card 3: Every wrong turn... we just kept going.
- card 4: And somehow... it still got us there.
- card 5: Plans get messy... and they still lead you home.
- card 5: Even the crooked ones.

## Keywords (for post.md)
Primary: road map life lesson. Secondary: plans going wrong, getting home, life detours.

Next: save the owner's images as `src_card1..5.png`, `python3 tools/prep_cards.py reels/030_road-map`, then `python3 tools/build_story_reel.py reels/030_road-map`.
