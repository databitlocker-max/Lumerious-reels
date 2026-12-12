# 027 The Locker Combination — Story Cards plan

Lesson: You forgot it every September, and your hands remembered by October. What you've learned is still in you, even when you forget.

## Image settings (STYLE_GUIDE §2.1, updated for Deep 12 Dec 2026)
Qwen-Image (Hugging Face), 9:16, seed 549397479, randomize off. Negative prompt: "text, letters, words, numbers, signs, logos, watermark, writing, labels, blurry, low resolution, extra fingers, deformed".
Every prompt starts with the style: "cute flat storybook illustration, soft gouache texture, light film grain, midnight navy and warm amber palette." Deep's look, word for word: "a small gentle 7-year-old kid with a soft round face, short dark brown hair, tiny black dot eyes, rosy pink cheeks, oversized mustard-yellow knitted beanie with a big pom-pom, long navy knitted scarf, chunky cream cable-knit sweater". Kid and action in the lower half; upper half calm and empty.

## The 5 images

1. The place: an empty 1990s school hallway after the bell, a row of blue metal lockers in the lower half, afternoon sun through tall windows making amber stripes on the floor; Deep, small backpack on, walking toward the lockers. Upper half: plain soft wall.
   On screen: Remember every / September,

2. The person: Deep at his locker, three-quarter view, head tilted, puzzled little frown, one finger hovering near the round combination lock (no numbers readable).
   On screen: staring at your lock, / mind blank,

3. The action: Deep smiling confidently, eyes half closed, his small hand quickly spinning the dial, little motion swirl lines, golden autumn sunlight.
   On screen: until one day / your hands just knew

4. The loving detail: Deep happily swinging the locker door open; inside a crayon sun doodle and a small photo strip taped to the door, a red hoodie on the hook, orange leaves on the floor.
   On screen: and spun it open / without thinking?

5. The result: Deep walking happily down the hallway in golden October light, backpack on one shoulder, orange trees through the windows, a few leaves drifting.
   On screen: You might forget. / But what you've learned / is still in you.


## Narration (Bella, timings re-checked 12 Dec 2026: all lines inside the card limits, ends 18.99 s)

- card 1: Hey... remember the first day back?
- card 2: You'd stand at that locker... and the numbers? Totally gone.
- card 3: Then a few weeks later, your hands just knew.
- card 4: Spin, spin, click. Without even thinking.
- card 5: You might forget sometimes.
- card 5: But what you've learned... it's still right there in you.


Status: text, narration and image prompts ready; images pending (Hugging Face ZeroGPU quota exceeded on 12 Dec 2026). Build after card1–5.png are added: `python3 tools/build_story_reel.py reels/027_locker-combination`
