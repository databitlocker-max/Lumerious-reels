# 032 The Missed Exit: Milo Story Cards plan (prompted 20 Dec 2026)

Lesson (word for word): The Missed Exit: Missing your exit doesn't end the trip; it just adds a few miles. Detours are part of the road too.

Story: Milo rides at dusk, watching a blank green exit shape slide past. He gasps, a grown-up's hand taps the wheel calmly, he hunches in worry, then the sky opens up in orange and blue and he smiles.
Setting: dusk, deep indigo-navy wall, small olive backpack.

## Step 1: master prompt (paste first, with `brand/character/milo_reference_3d.png` attached; new Gemini chat)
```
Use the attached image as the exact character reference for Milo. Keep him identical in every image I ask for next.

MILO: a small gentle child with a big round smooth bald head and ONE single small dark-brown curl of hair on top, large dark glossy eyes with tiny highlights, soft rosy cheeks, tiny nose, small ears, a gentle small smile. Thick hand-knitted mustard-amber scarf with fringe, navy fleece zip jacket with ONE small gold star on the left chest, cream knit sweater under it, charcoal trousers, navy sneakers with cream soles. A small olive backpack.

STYLE for every image: soft 3D clay-and-felt render, soft dusk light in orange and blue through a car window, shallow depth of field, midnight navy and warm amber palette, light film grain, cosy, nostalgic, hopeful.

FRAMING RULES (very important, apply to every image):
- Vertical 9:16 (1080x1920).
- The TOP 40% of the frame is a calm, plain, DARK wall in deep dusk navy (plain sky and car roof, no clouds, no lights), darker than the rest of the picture, with no objects, no lights, no pictures and no windows in it, because words are added there later. Never a light or peach wall: cream text must stay crisp.
- Milo and every important object stay between 42% and 80% of the frame height measured from the top. His feet and anything important end by 80%. The bottom 20% is only calm floor, nothing important. No tall object may rise above 38% of the frame height: nothing rises above the dark upper band: show only the low dashboard, the seat and a sliver of horizon low in the frame.
- Milo's face is clearly visible and well lit. Other people are never shown with faces: only from behind or as a hand. The exit sign is a small, low green rectangle with no letters or arrows.
- No text, letters, numbers, signs or logos anywhere.

Reply "ready" and wait for my scene.
```

## Step 2: one scene at a time
1. `Scene 1: the back seat of a car at dusk, Milo buckled in with his small backpack on his lap, looking out of the side window with a wistful, curious look, face three-quarter view and clearly visible, a small blank green highway sign (no letters) sliding past low in the window, soft orange and blue sky low on the horizon.`
2. `Scene 2: Milo turns, eyes wide and mouth in a tiny 'o', pointing back at the window as the little green sign drifts past, a worried little frown, face clearly visible, dusk light on his cheek.`
3. `Scene 3: a grown-up's hand and forearm only (denim sleeve, no face) resting calmly on the front seat's headrest, thumb up in a reassuring way; Milo leans forward with a hopeful, unsure half-smile, face clearly visible.`
4. `Scene 4: Milo pressing his cheek and palm against the cool car window, eyes shining, watching a long stream of red taillights curve ahead like a ribbon, a soft amazed smile, face clearly visible, the dusk glow warm.`
5. `Scene 5: Milo in the same seat, hands folded around his backpack straps, looking out at a huge soft sky of orange and blue with a few warm taillights far ahead, a calm happy hopeful smile, face clearly visible. Upper 40% stays a plain dark dusk-navy band.`

If Milo drifts (curl, scarf or star missing or on the wrong side), re-attach the sheet and add "Keep Milo exactly as the sheet". Upload the five images in order.

## On-screen text (spec_cards.json; `*` = amber payoff; 33 words)
1. Remember when we / missed our exit,
2. and thought it / was ruined,
3. but it was just / a few more miles?
4. under a wide / open sky,
5. Missing an exit / isn't the end. / *Just more road.*

## Narration (Bella; 44 spoken words; timings still to be checked by the build)
- card 1: Hey... remember when we missed that exit?
- card 2: You went so quiet... like it was ruined.
- card 3: But it was just... a few more miles.
- card 4: And look at that sky... wide open.
- card 5: Missing an exit... isn't the end.
- card 5: It's just more road... and you're still going.

## Keywords (for post.md)
Primary: missed exit life lesson. Secondary: detours in life, road trip memories, starting over.

Next: save the owner's images as `src_card1..5.png`, `python3 tools/prep_cards.py reels/032_missed-exit`, then `python3 tools/build_story_reel.py reels/032_missed-exit`.
