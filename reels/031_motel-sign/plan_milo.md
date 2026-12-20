# 031 The Motel Sign: Milo Story Cards plan (prompted 20 Dec 2026)

Lesson (word for word): The Motel Sign: Half the letters are burned out, but tired drivers still pull in. You don't have to shine perfectly to give someone rest.

Story: Milo, tired, stands in an empty rainy motel parking lot at night under a small low neon sign with half its glowing bars burned out. A grown-up's hand turns on one warm room light, Milo steps into its glow, and at the end the dim sign and warm window sit side by side.
Setting: rainy night, midnight navy wall, small olive backpack.

## Step 1: master prompt (paste first, with `brand/character/milo_reference_3d.png` attached; new Gemini chat)
```
Use the attached image as the exact character reference for Milo. Keep him identical in every image I ask for next.

MILO: a small gentle child with a big round smooth bald head and ONE single small dark-brown curl of hair on top, large dark glossy eyes with tiny highlights, soft rosy cheeks, tiny nose, small ears, a gentle small smile. Thick hand-knitted mustard-amber scarf with fringe, navy fleece zip jacket with ONE small gold star on the left chest, cream knit sweater under it, charcoal trousers, navy sneakers with cream soles. A small olive backpack.

STYLE for every image: soft 3D clay-and-felt render, cinematic night lighting, rain-wet asphalt reflecting warm amber and a little pink neon, shallow depth of field, midnight navy and warm amber palette, light film grain, cosy, nostalgic, hopeful.

FRAMING RULES (very important, apply to every image):
- Vertical 9:16 (1080x1920).
- The TOP 40% of the frame is a calm, plain, DARK wall in deep midnight navy (plain night sky and wall, no stars, no clouds, no lights), darker than the rest of the picture, with no objects, no lights, no pictures and no windows in it, because words are added there later. Never a light or peach wall: cream text must stay crisp.
- Milo and every important object stay between 42% and 80% of the frame height measured from the top. His feet and anything important end by 80%. The bottom 20% is only calm floor, nothing important. No tall object may rise above 38% of the frame height: the neon sign is a small, low, roadside sign on a short post that ends below 38%, and the motel is a single-storey row of doors with a low roof.
- Milo's face is clearly visible and well lit. Other people are never shown with faces: only from behind or as a hand. The neon sign is only glowing bars and blank shapes with a few dark, burned-out gaps: no letters or symbols.
- No text, letters, numbers, signs or logos anywhere.

Reply "ready" and wait for my scene.
```

## Step 2: one scene at a time
1. `Scene 1: an empty roadside motel parking lot at night in light rain, wet asphalt reflecting warm light, a short low neon sign on a post made of glowing amber bars with a few dark burned-out gaps (no letters at all), a single-storey row of doors behind. Milo stands in front of the sign with his small backpack on, droplets on his scarf, looking up at it with a tired, wistful little smile, face clearly visible.`
2. `Scene 2: Milo stands in the rain, shoulders low, scarf damp, rubbing one tired eye with the back of his hand and looking at the dark empty doorways, face clearly visible, a soft sleepy frown, the neon glow warm on his cheek.`
3. `Scene 3: one motel room window turns on its warm yellow light; a grown-up's hand only (no face, knit cardigan sleeve) is seen pulling the curtain back from inside. Milo turns toward it from the wet lot, a spark of relief in his eyes, face clearly visible.`
4. `Scene 4: Milo stepping through an open motel room door into a warm glow, a grown-up's hand holding the door and handing him a folded blanket, steam rising from a small mug on a table behind, Milo smiling softly with closed eyes in relief, face clearly visible.`
5. `Scene 5: night again, outside: the dim half-lit neon sign on its short post to the left, the warm room window glowing to the right, Milo standing between them in his scarf, the rain gentle, looking toward the warm window with a calm, happy, grateful smile, face clearly visible. Upper 40% stays a plain dark navy wall.`

If Milo drifts (curl, scarf or star missing or on the wrong side), re-attach the sheet and add "Keep Milo exactly as the sheet". Upload the five images in order.

## On-screen text (spec_cards.json; `*` = amber payoff; 31 words)
1. Remember that motel / sign, half its / letters out,
2. flickering in the rain,
3. and a tired driver / pulled in anyway,
4. just to rest?
5. You don't have / to shine perfectly / *to give rest.*

## Narration (Bella; 41 spoken words; timings still to be checked by the build)
- card 1: Hey... do you remember that old motel sign?
- card 2: Half of it dark... flickering in the rain.
- card 3: And a tired driver... pulled in anyway.
- card 4: Just needing one warm light.
- card 5: You don't have to shine perfectly.
- card 5: Just stay on... for someone who's tired.

## Keywords (for post.md)
Primary: kindness for tired people. Secondary: giving rest, imperfect but welcoming, life lesson.

Next: save the owner's images as `src_card1..5.png`, `python3 tools/prep_cards.py reels/031_motel-sign`, then `python3 tools/build_story_reel.py reels/031_motel-sign`.
