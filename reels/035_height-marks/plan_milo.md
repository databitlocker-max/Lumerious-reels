# 035 The Height Marks: Milo Story Cards plan (prompted 20 Dec 2026)

Lesson (word for word): The Height Marks: Pencil lines on the doorframe, each one a little higher. Growth is easy to miss until you look back at where you stood.

Story: In a bright kitchen with a moving box on the floor, Milo studies a low wooden door post covered in small pencil lines, stands against it, a grown-up's hand marks his new height, and he looks back down at the lowest mark.
Setting: soft morning kitchen, deep warm brown wall, no backpack.

## Step 1: master prompt (paste first, with `brand/character/milo_reference_3d.png` attached; new Gemini chat)
```
Use the attached image as the exact character reference for Milo. Keep him identical in every image I ask for next.

MILO: a small gentle child with a big round smooth bald head and ONE single small dark-brown curl of hair on top, large dark glossy eyes with tiny highlights, soft rosy cheeks, tiny nose, small ears, a gentle small smile. Thick hand-knitted mustard-amber scarf with fringe, navy fleece zip jacket with ONE small gold star on the left chest, cream knit sweater under it, charcoal trousers, navy sneakers with cream soles. No backpack in these scenes.

STYLE for every image: soft 3D clay-and-felt render, soft warm morning light from the side, shallow depth of field, midnight navy and warm amber palette, light film grain, cosy, nostalgic, hopeful.

FRAMING RULES (very important, apply to every image):
- Vertical 9:16 (1080x1920).
- The TOP 40% of the frame is a calm, plain, DARK wall in deep warm brown (a plain dark kitchen wall, no cabinets, no windows, no clock), darker than the rest of the picture, with no objects, no lights, no pictures and no windows in it, because words are added there later. Never a light or peach wall: cream text must stay crisp.
- Milo and every important object stay between 42% and 80% of the frame height measured from the top. His feet and anything important end by 80%. The bottom 20% is only calm floor, nothing important. No tall object may rise above 38% of the frame height: the wooden door post is a short post that ends at about 42% of the frame height (nothing above it), covered in small plain horizontal pencil lines; a low moving box sits on the floor.
- Milo's face is clearly visible and well lit. Other people are never shown with faces: only from behind or as a hand. The pencil lines have no numbers, dates or letters beside them, only plain short lines.
- No text, letters, numbers, signs or logos anywhere.

Reply "ready" and wait for my scene.
```

## Step 2: one scene at a time
1. `Scene 1: a sunny kitchen corner in soft morning light, a short wooden door post (top ending near 42% of frame height) with rows of small plain horizontal pencil lines climbing it, a low cardboard moving box on the floor beside it (blank, no printing). Milo stands facing us beside the post, one hand lightly touching a low pencil line, a wistful, curious little smile, face clearly visible.`
2. `Scene 2: Milo crouches next to the post, looking at the lowest pencil line and then at his own knee, eyes wide with wonder, a tiny gasp, face clearly visible, morning light on his cheek.`
3. `Scene 3: Milo stands very straight with his back against the post and his chin up, heels together, a slightly funny proud posture, tiptoeing just a tiny bit, face clearly visible and looking at us.`
4. `Scene 4: a grown-up's hand and forearm only (no face, sweater sleeve) laying a pencil flat on top of Milo's head and drawing a fresh line on the post, Milo holding very still with a nervous smile, face clearly visible.`
5. `Scene 5: Milo stepping back and looking over his shoulder at the post's neat ladder of pencil lines, the newest line fresh and dark at the top of the ladder, a soft amazed proud smile, face clearly visible, the moving box beside him. Upper 40% stays a plain dark warm-brown wall.`

If Milo drifts (curl, scarf or star missing or on the wrong side), re-attach the sheet and add "Keep Milo exactly as the sheet". Upload the five images in order.

## On-screen text (spec_cards.json; `*` = amber payoff; 28 words)
1. Remember those pencil / marks on the doorframe,
2. each one a / little higher,
3. and you never / noticed growing,
4. inch by quiet inch,
5. Easy to miss, / *until you* / *look back.*

## Narration (Bella; 42 spoken words; timings still to be checked by the build)
- card 1: Hey... remember those pencil marks on the doorframe?
- card 2: Each one... a little higher than the last.
- card 3: And you never felt it... happening.
- card 4: Just an inch... at a time.
- card 5: Growth is easy to miss... until you look back.
- card 5: Look how far you've come.

## Keywords (for post.md)
Primary: growing up life lesson. Secondary: height marks on the doorframe, personal growth, looking back.

Next: save the owner's images as `src_card1..5.png`, `python3 tools/prep_cards.py reels/035_height-marks`, then `python3 tools/build_story_reel.py reels/035_height-marks`.
