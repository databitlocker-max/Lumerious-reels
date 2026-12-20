# 036 The Tooth Fairy Coin: Milo Story Cards plan (prompted 20 Dec 2026)

Lesson (word for word): The Tooth Fairy Coin: A parent stayed up past midnight just to keep a little magic alive. Some of the biggest love happens while you're asleep.

Story: At night in a small bedroom with a nightlight, Milo finds a shiny coin under his pillow corner, wonders how it got there, a grown-up's hand tucks his blanket in, and he drifts to sleep with the coin in his palm and the nightlight glowing.
Setting: night bedroom, midnight navy wall, no backpack.

## Step 1: master prompt (paste first, with `brand/character/milo_reference_3d.png` attached; new Gemini chat)
```
Use the attached image as the exact character reference for Milo. Keep him identical in every image I ask for next.

MILO: a small gentle child with a big round smooth bald head and ONE single small dark-brown curl of hair on top, large dark glossy eyes with tiny highlights, soft rosy cheeks, tiny nose, small ears, a gentle small smile. Thick hand-knitted mustard-amber scarf with fringe, navy fleece zip jacket with ONE small gold star on the left chest, cream knit sweater under it, charcoal trousers, navy sneakers with cream soles. No backpack in these scenes.

STYLE for every image: soft 3D clay-and-felt render, cinematic night lighting with a soft amber nightlight and cool blue shadows, shallow depth of field, midnight navy and warm amber palette, light film grain, cosy, nostalgic, hopeful.

FRAMING RULES (very important, apply to every image):
- Vertical 9:16 (1080x1920).
- The TOP 40% of the frame is a calm, plain, DARK wall in deep midnight navy (plain night wall, no window, no stars, no moon), darker than the rest of the picture, with no objects, no lights, no pictures and no windows in it, because words are added there later. Never a light or peach wall: cream text must stay crisp.
- Milo and every important object stay between 42% and 80% of the frame height measured from the top. His feet and anything important end by 80%. The bottom 20% is only calm floor, nothing important. No tall object may rise above 38% of the frame height: the bed is low, the pillow and bedside table are low, and the nightlight is a small plug-in lamp near the floor.
- Milo's face is clearly visible and well lit. Other people are never shown with faces: only from behind or as a hand. The coin is plain, with no marks, numbers or faces on it.
- No text, letters, numbers, signs or logos anywhere.

Reply "ready" and wait for my scene.
```

## Step 2: one scene at a time
1. `Scene 1: a small child's bedroom at night, a low bed with a patchwork quilt, a small amber nightlight glowing near the floor, the corner of a pillow lifted to show one shiny gold coin. Milo sits up in bed in his scarf and cream sweater, looking at the coin with wide, wondering eyes and a small wistful smile, face clearly visible.`
2. `Scene 2: Milo holds the shiny coin up between two fingers in front of his face in the amber glow, one eye squinting at it, wondering how it got there, a curious tilt of his head, face clearly visible.`
3. `Scene 3: Milo peeking over the blanket toward the dark doorway of the room, eyes wide, a tiny hopeful smile, the nightlight glowing, face clearly visible; in the doorway only a soft silhouette of someone's slipper-covered foot tiptoeing away (no face).`
4. `Scene 4: a grown-up's hand and forearm only (no face, soft robe sleeve) gently tucking the blanket up under Milo's chin and smoothing his curl, Milo with a sleepy, loved, happy smile, face clearly visible, the nightlight glowing warm.`
5. `Scene 5: Milo asleep, tucked in, peaceful face clearly visible on the pillow, one hand resting open on the quilt with the shiny coin in his palm, the nightlight glowing, calm warm hopeful night mood. Upper 40% stays a plain dark navy wall.`

If Milo drifts (curl, scarf or star missing or on the wrong side), re-attach the sheet and add "Keep Milo exactly as the sheet". Upload the five images in order.

## On-screen text (spec_cards.json; `*` = amber payoff; 33 words)
1. Remember waking up / to a shiny coin / under your pillow,
2. when someone stayed up / past midnight,
3. tiptoeing in / so quietly,
4. just to keep / the magic alive?
5. The biggest love / *happens while* / *you sleep.*

## Narration (Bella; 42 spoken words; timings still to be checked by the build)
- card 1: Hey... remember that shiny coin under your pillow?
- card 2: Someone stayed up... way past midnight.
- card 3: Tiptoeing in... so you wouldn't wake.
- card 4: Just to keep the magic... alive for you.
- card 5: The biggest love... happens while you sleep.
- card 5: And you were loved... the whole time.

## Keywords (for post.md)
Primary: tooth fairy magic. Secondary: parents' love, childhood memories, life lesson.

Next: save the owner's images as `src_card1..5.png`, `python3 tools/prep_cards.py reels/036_tooth-fairy-coin`, then `python3 tools/build_story_reel.py reels/036_tooth-fairy-coin`.
