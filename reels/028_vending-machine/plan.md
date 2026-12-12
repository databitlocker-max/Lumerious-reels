# 028 The Vending Machine at 3 A.M. — Story Cards plan (Deep)

Lesson: In the hospital waiting room, it's the only thing still lit. Sometimes hope just means something stays on with you.

## Image settings (STYLE_GUIDE §2.1)
Qwen-Image (Hugging Face), 9:16, seed 549397479, randomize off. Negative prompt: "text, letters, words, numbers, signs, logos, watermark, writing, labels, blurry, low resolution, extra fingers, deformed".
Every prompt starts with the style: "cute flat storybook illustration, soft gouache texture, light film grain, midnight navy and warm amber palette." Deep's look, word for word: "a small gentle 7-year-old kid with a soft round face, short dark brown hair, tiny black dot eyes, rosy pink cheeks, oversized mustard-yellow knitted beanie with a big pom-pom, long navy knitted scarf, chunky cream cable-knit sweater". Kid and action in the lower half; upper half calm and empty. Other people faceless (hands, from behind).

## The 5 images

1. The place: a quiet hospital waiting room at 3 a.m., rows of empty chairs, cool blue night light, one glowing vending machine casting warm amber light, a jacket left on a chair; Deep sits small in one chair, feet dangling. Upper half: plain dim wall.
   On screen: Remember that night / in the waiting room,

2. The person: Deep beside a sleeping grown-up seen from behind (head tipped back), Deep wide awake, hugging his scarf, looking up at a plain round wall clock with no numbers; most lights off. Upper half: dark empty wall.
   On screen: when everything went / dark and quiet,

3. The action: Deep standing in front of the glowing vending machine, both small palms on the glass, warm amber light on his face, soft smile. Upper half: plain dark wall.
   On screen: but the vending machine / kept glowing,

4. The loving detail: a grown-up's hand (no face) handing Deep a warm paper cup of cocoa with curling steam, a jacket draped over Deep's shoulders, vending machine glow behind.
   On screen: keeping you company / till morning?

5. The result: Deep asleep, leaning on a grown-up's arm (grown-up from behind) in the waiting-room chairs, still holding the empty cup, the vending machine still glowing, pale pink dawn in the window. Upper half: calm dawn sky in the window / plain wall.
   On screen: Sometimes hope is just / a light that / *stays on with you.*

## Narration (Bella; timings checked 12 Dec 2026, all inside the card limits, ends 18.83 s)
- card 1: Hey... remember a night like this?
- card 2: Everyone else asleep... and the clock barely moving.
- card 3: But that little machine just kept humming, all night,
- card 4: like it was staying up with you. On purpose.
- card 5: Sometimes hope is just a light that stays on.
- card 5: And it stays on for you.

Status: text, narration and image prompts ready; images pending (Hugging Face ZeroGPU quota exceeded on 12 Dec 2026). Build after card1–5.png are added: `python3 tools/build_story_reel.py reels/028_vending-machine`
