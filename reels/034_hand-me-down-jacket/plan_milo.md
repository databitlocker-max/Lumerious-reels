# 034 The Hand-Me-Down Jacket: Milo Story Cards plan (prompted 20 Dec 2026)

Lesson (word for word): The Hand-Me-Down Jacket: It fit your older brother first, then you, then your cousin. Love gets passed down in the things we wear out together.

Story: In a sunny entryway Milo finds a worn denim jacket on a low coat hook, tries it on over his own clothes (sleeves too long), a grown-up's hand rolls the cuffs, and he wears it proudly beside a low bench.
Setting: bright afternoon entryway, deep warm brown wall, small olive backpack.

## Step 1: master prompt (paste first, with `brand/character/milo_reference_3d.png` attached; new Gemini chat)
```
Use the attached image as the exact character reference for Milo. Keep him identical in every image I ask for next.

MILO: a small gentle child with a big round smooth bald head and ONE single small dark-brown curl of hair on top, large dark glossy eyes with tiny highlights, soft rosy cheeks, tiny nose, small ears, a gentle small smile. Thick hand-knitted mustard-amber scarf with fringe, navy fleece zip jacket with ONE small gold star on the left chest, cream knit sweater under it, charcoal trousers, navy sneakers with cream soles. A small olive backpack.

STYLE for every image: soft 3D clay-and-felt render, warm golden afternoon sunlight slanting in through a screen door, shallow depth of field, midnight navy and warm amber palette, light film grain, cosy, nostalgic, hopeful.

FRAMING RULES (very important, apply to every image):
- Vertical 9:16 (1080x1920).
- The TOP 40% of the frame is a calm, plain, DARK wall in deep warm brown (a plain dark wooden wall with no photos, no hooks, no shelves), darker than the rest of the picture, with no objects, no lights, no pictures and no windows in it, because words are added there later. Never a light or peach wall: cream text must stay crisp.
- Milo and every important object stay between 42% and 80% of the frame height measured from the top. His feet and anything important end by 80%. The bottom 20% is only calm floor, nothing important. No tall object may rise above 38% of the frame height: the coat hooks are on a low wooden bench-and-hook board at child height that ends below 38%, and the screen door shows only as a low glowing sliver.
- Milo's face is clearly visible and well lit. Other people are never shown with faces: only from behind or as a hand. In scenes 3 to 5 Milo wears the big worn denim jacket over his own jacket; his scarf, curl and star stay visible.
- No text, letters, numbers, signs or logos anywhere.

Reply "ready" and wait for my scene.
```

## Step 2: one scene at a time
1. `Scene 1: a cosy entryway in warm afternoon light, a low wooden bench with a row of low child-height coat hooks, one worn faded denim jacket with a patched elbow hanging on a hook, a pair of old sneakers on the floor below. Milo stands in front of the hooks with his small backpack on, looking up at the jacket with a curious, wistful smile, face clearly visible.`
2. `Scene 2: Milo holds the denim jacket up in both arms, sleeves dangling, sniffing it gently with a soft smile and eyes closed as if it smells of home, face clearly visible, the afternoon sun on his cheek.`
3. `Scene 3: Milo wearing the huge worn denim jacket over his own, the sleeves hanging far past his hands, shoulders drooping off, a funny proud grin, face clearly visible.`
4. `Scene 4: a grown-up's hand and forearm only (no face, flannel sleeve) kneeling beside him, gently rolling up the too-long denim cuffs, one cuff at a time, while Milo watches with a soft surprised smile, face clearly visible, sun streaking across the floor.`
5. `Scene 5: Milo standing tall in the sunny entryway in the rolled-cuff denim jacket, hands in the pockets, a calm proud warm smile, face clearly visible, the empty hook beside him and the screen-door glow low behind him. Upper 40% stays a plain dark warm-brown wall.`

If Milo drifts (curl, scarf or star missing or on the wrong side), re-attach the sheet and add "Keep Milo exactly as the sheet". Upload the five images in order.

## On-screen text (spec_cards.json; `*` = amber payoff; 31 words)
1. Remember that old / jacket on the hook,
2. your brother's first,
3. then yours, / then your cousin's,
4. worn soft by / everyone you love?
5. Love is passed down / *in what we wear* / *out together.*

## Narration (Bella; 44 spoken words; timings still to be checked by the build)
- card 1: Hey... remember that old jacket by the door?
- card 2: It was your brother's first... way too big.
- card 3: Then it was yours... then your cousin's.
- card 4: Worn so soft... by everyone you love.
- card 5: Love is passed down... in what we wear together.
- card 5: And it still fits... somehow.

## Keywords (for post.md)
Primary: hand-me-down love. Secondary: family traditions, siblings and cousins, life lesson.

Next: save the owner's images as `src_card1..5.png`, `python3 tools/prep_cards.py reels/034_hand-me-down-jacket`, then `python3 tools/build_story_reel.py reels/034_hand-me-down-jacket`.
