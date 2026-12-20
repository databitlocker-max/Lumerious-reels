# 033 The Diner Refill: Milo Story Cards plan (prompted 20 Dec 2026)

Lesson (word for word): The Diner Refill: She tops off your cup before you even ask. The kindest people notice what you need without making you say it.

Story: Milo sits on a chrome stool at a late-night diner counter, tired. A grown-up's hand tops off his small mug before he asks, he blinks in surprise, takes a sip, and the glow of the neon window warms the counter.
Setting: late-night diner, deep warm brown wall, no backpack.

## Step 1: master prompt (paste first, with `brand/character/milo_reference_3d.png` attached; new Gemini chat)
```
Use the attached image as the exact character reference for Milo. Keep him identical in every image I ask for next.

MILO: a small gentle child with a big round smooth bald head and ONE single small dark-brown curl of hair on top, large dark glossy eyes with tiny highlights, soft rosy cheeks, tiny nose, small ears, a gentle small smile. Thick hand-knitted mustard-amber scarf with fringe, navy fleece zip jacket with ONE small gold star on the left chest, cream knit sweater under it, charcoal trousers, navy sneakers with cream soles. No backpack in these scenes.

STYLE for every image: soft 3D clay-and-felt render, cinematic night lighting with warm amber diner lamps and a soft red-pink neon glow through the window, shallow depth of field, midnight navy and warm amber palette, light film grain, cosy, nostalgic, hopeful.

FRAMING RULES (very important, apply to every image):
- Vertical 9:16 (1080x1920).
- The TOP 40% of the frame is a calm, plain, DARK wall in deep warm brown (a plain dark diner wall with no shelves, no menu boards, no lights), darker than the rest of the picture, with no objects, no lights, no pictures and no windows in it, because words are added there later. Never a light or peach wall: cream text must stay crisp.
- Milo and every important object stay between 42% and 80% of the frame height measured from the top. His feet and anything important end by 80%. The bottom 20% is only calm floor, nothing important. No tall object may rise above 38% of the frame height: the counter is low, the stools are low, and the coffee pot is a small glass pot no taller than the counter edge plus a hand.
- Milo's face is clearly visible and well lit. Other people are never shown with faces: only from behind or as a hand. The neon in the window is a soft out-of-focus glow only, low in the frame, with no letters.
- No text, letters, numbers, signs or logos anywhere.

Reply "ready" and wait for my scene.
```

## Step 2: one scene at a time
1. `Scene 1: a classic American diner counter at night, a long low chrome-edged counter and one round chrome stool with a red seat, a small white mug on a saucer in front of it, a soft pink-red neon glow low through a window behind. Milo sits on the stool, hands wrapped around the empty mug, a tired, wistful little smile, face clearly visible.`
2. `Scene 2: Milo looks down into the nearly empty mug, then up at the dark rim of the counter, eyes sleepy, a small thoughtful frown, face clearly visible, warm amber lamp light on his cheek.`
3. `Scene 3: a grown-up's hand and forearm only (white diner apron, no face) tilting a small glass pot to pour into Milo's mug, a thin gentle stream and steam, Milo has not asked, he blinks in soft surprise, face clearly visible.`
4. `Scene 4: Milo wraps both hands around the full warm mug and lifts it to just below his chin, eyes closed, breathing in the steam, a little pie slice on a small plate beside the saucer, a soft grateful smile, face clearly visible.`
5. `Scene 5: the diner counter in warm light, Milo on his stool smiling softly toward the grown-up's hand (still only a hand and sleeve) resting on the counter beside the pot, mug full and steaming, neon glow in the window, calm warm hopeful mood, face clearly visible. Upper 40% stays a plain dark warm-brown wall.`

If Milo drifts (curl, scarf or star missing or on the wrong side), re-attach the sheet and add "Keep Milo exactly as the sheet". Upload the five images in order.

## On-screen text (spec_cards.json; `*` = amber payoff; 31 words)
1. Remember the diner
2. where your cup got / refilled before / you even asked,
3. no words, / just a quiet nod,
4. like she already / knew?
5. The kindest people / *notice before you* / *have to ask.*

## Narration (Bella; 43 spoken words; timings still to be checked by the build)
- card 1: Hey... remember that little diner at night?
- card 2: Your cup was filled... before you even asked.
- card 3: No words... just a quiet little nod.
- card 4: Like she already knew... what you needed.
- card 5: The kindest people notice... before you have to ask.
- card 5: Hold on to those people.

## Keywords (for post.md)
Primary: kindness without asking. Secondary: noticing others' needs, diner memories, quiet love.

Next: save the owner's images as `src_card1..5.png`, `python3 tools/prep_cards.py reels/033_diner-refill`, then `python3 tools/build_story_reel.py reels/033_diner-refill`.
