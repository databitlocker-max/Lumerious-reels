#!/usr/bin/env python3
"""Safe-zone prep for Gemini card images (Milo format, 13 Dec 2026).
usage: python3 tools/prep_cards.py reels/NNN_slug
reads  src_card1.png .. src_card5.png (the raw Gemini images, any 9:16 size)
writes card1.png .. card5.png (941x1672): the top 90 px of empty dark wall is removed and the floor is extended
by 90 px at the bottom, so Milo sits about 5 % higher and clears the Reels buttons (bottom 15 %). Same shift on every card."""
import sys, os, cv2
folder = sys.argv[1]; SH = 90
for i in range(1, 6):
    im = cv2.imread(os.path.join(folder, f"src_card{i}.png"))
    if im is None: sys.exit(f"missing src_card{i}.png")
    im = cv2.resize(im, (941, 1672), interpolation=cv2.INTER_AREA)
    out = cv2.copyMakeBorder(im[SH:], 0, SH, 0, 0, cv2.BORDER_REFLECT)
    cv2.imwrite(os.path.join(folder, f"card{i}.png"), out)
print("cards ready in", folder)
