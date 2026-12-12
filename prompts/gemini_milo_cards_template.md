# Gemini image prompts — Milo Story Cards (locked 13 Dec 2026)

The owner makes the 5 images in Gemini (one chat per reel). Attach `brand/character/milo_reference_3d.png` (the 3D half of the Milo sheet). Reference reels: `reels/028_vending-machine/` (night) and `reels/027_locker-combination/` (day). Worked prompts: `plan_milo.md` in each.

## Step 1: master prompt (paste first, with the sheet attached; fill {{ }} per reel)
```
Use the attached image as the exact character reference for Milo. Keep him identical in every image I ask for next.

MILO: a small gentle child with a big round smooth bald head and ONE single small dark-brown curl of hair on top, large dark glossy eyes with tiny highlights, soft rosy cheeks, tiny nose, small ears, a gentle small smile. Thick hand-knitted mustard-amber scarf with fringe, navy fleece zip jacket with ONE small gold star on the left chest, cream knit sweater under it, charcoal trousers, navy sneakers with cream soles. {{No backpack in these scenes. / A small olive backpack.}}

STYLE for every image: soft 3D clay-and-felt render, {{cinematic night lighting / warm golden afternoon light}}, shallow depth of field, midnight navy and warm amber palette, light film grain, cosy, nostalgic, hopeful.

FRAMING RULES (very important, apply to every image):
- Vertical 9:16 (1080x1920).
- The TOP 40% of the frame is a calm, plain, DARK wall in {{deep midnight navy / deep warm brown}}, darker than the rest of the picture, with no objects, no lights and no windows in it, because words are added there later. Never a light or peach wall: cream text must stay crisp.
- Milo and every important object stay between 42% and 80% of the frame height measured from the top. His feet and anything important end by 80%. The bottom 20% is only calm floor, nothing important. No tall object (machine, door, shelf, tree) may rise above 38% of the frame height.
- Milo's face is clearly visible and well lit (except where I say otherwise). Other people are never shown with faces: only from behind or as a hand.
- No text, letters, numbers, signs or logos anywhere. A clock or lock has no numbers.

Reply "ready" and wait for my scene.
```

## Step 2: five scenes, one message each
1. The place + Milo, FACE VISIBLE (the hook: a wistful, curious or puzzled look; never his back).
2. The person: Milo and the problem or feeling.
3. The action.
4. The loving detail (another person only as a hand or from behind).
5. The result: a calm, warm, hopeful frame; the cover.
Each scene: one short paragraph, the setting, what Milo does, his expression, and "face clearly visible".

## Step 3: Claude's build
Save the raw images as `src_card1.png` … `src_card5.png` in `reels/NNN_slug/`, then:
`python3 tools/prep_cards.py reels/NNN_slug` (safe-zone shift), then `python3 tools/build_story_reel.py reels/NNN_slug`.
Check frames: text must never touch an object; if it does, shorten or re-break that card's lines (1–3 lines per card). Bottom 15 % must hold nothing important.
