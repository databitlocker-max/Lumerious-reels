# Lumerious — Locked Reel Style Guide

This is the Lumerious identity. Every reel must follow it exactly so the audience recognises a Lumerious reel before reading the name.
Reference reel: `reels/001_left-on-kitchen-light/` (approved 28 Nov 2026).
All values below are hard-coded in `tools/build_reel.py`. Do not change them per reel.

## 1. Format
| Item | Value |
|---|---|
| Aspect ratio | 9:16 vertical |
| Resolution | 1080 × 1920 |
| Frame rate | 30 fps (Gemini clip slowed to 2/3 speed, in-between frames interpolated) |
| Length | about 15.5 s (10 s Gemini clip → 15 s main + 0.5 s cover ending) |
| Codec | H.264 High, CRF 17, AAC 192 kbps, loudness −16 LUFS |
| Platforms | Facebook Reels, YouTube Shorts (Instagram Reels when connected) |

## 2. Safe zones (crop-proof for feed previews and grids)
- Text never above y = 220 px (it survives Facebook's 4:5 feed crop and Instagram's 3:4 grid crop).
- Kaia's face sits in the centre band, about y = 350–1200 px.
- Bottom 400 px and right 120 px: nothing important (caption, buttons, profile).
- The picture is shifted down by 440 px and the top is filled with a soft stretch of the ceiling. This frees the top for text and frames out the Gemini mark.
- Only allowed per-reel adjustment (approved by the owner 28 Nov 2026): if her head rises into the text or signature at any moment, set `"shift"` in spec.json up to 520 px. Nothing else about the layout changes.
- Owner decision 4 Dec 2026: a shift as high as 300 px is allowed when 440–520 pushes her gestures (wave, hand, key object) into the bottom 400 px. First used on 016 and 017. Check that her head stays clear of the text and the Gemini mark stays out of frame.

## 3. Character: Kaia (must match `brand/character/`)
Early twenties; big warm brown eyes with long lashes; rosy cheeks with light freckles; gentle small smile; dark brown hair in a messy high bun with loose wispy strands; oversized cream chunky-knit sweater; light-blue high-waisted mom jeans with rolled cuffs; white sneakers; brown leather backpack. 3D animated feature-film style, warm cinematic light. Slow, natural human pace.

## 4. Text
| Element | Font | Size | Colour | Position |
|---|---|---|---|---|
| Hook (opening and cover) | Lora SemiBold | 94 px | warm white `#FFFAF2`, key word in amber italic | lines at y 290 / 402 |
| Lesson sentence A (hook sentence) | Lora Medium | 50 px | warm white `#FFFAF2` | starts y 220, line step 64 |
| Lesson sentence B (payoff) | Lora Medium | 44 px | soft warm white `#F0E9DE` | 24 px gap after A, line step 58 |
| Accent phrases (1–2 per reel) | Lora Medium Italic | same as its line | lamp amber `#FFC670` | inline |
| Signature | Lora SemiBold, letter-spaced, caps | 24 px | `#FFECCD` at 85% | "— LUMERIOUS" under the text block |

- Soft drop shadow (blur 6) plus a dark top gradient. No caption boxes, no emojis on screen, no bold or caps for emphasis.
- Centred. Lines are 22–30 characters where possible and break at natural pauses (one thought per line). No single-word last lines.
- Sentence A is the first sentence of the lesson; sentence B is the rest.
- If the lesson is longer than 6 lines in total, shorten line breaks, never the font size.

## 5. Hook (opening and thumbnail)
- 3–6 words. A question or open loop that the reel answers. Never misleading.
- 2 lines; the key word, which must be in the scene, goes in amber italic (for example "Who left this / *light on?*").
- On screen from frame 0 to 1.8 s over the moving opening, then it dissolves.

## 6. Timeline
| Time | What happens |
|---|---|
| 0 – 1.8 s | Opening motion + hook + signature (no still frame at the start) |
| 1.9 s → | Sentence A lines fade in with a 12 px rise, 0.25 s apart |
| ~2.8 s → | Sentence B lines, 0.2 s apart, then signature |
| until main − 1.3 s | Full lesson stays on screen |
| last 1.2 s | Lesson fades out → 0.7 s dissolve into the cover frame (thumbnail) → loops back to the opening |

## 7. Look
Lanczos upscale + light unsharp mask, contrast 1.04, saturation 1.06, gamma 0.98, soft vignette. Ambient audio from the clip only (no music baked in; add a trending sound in-app if wanted).

## 8. Cover / thumbnail
- An emotional frame of Kaia (face clearly visible, looking at the key object), 1.2× zoom, same 440 px top shift.
- Hook text and signature in the exact positions above.
- Saved as `cover.png`; it is the last frame of the reel. Buffer thumbnail offset = (duration − 0.3 s) × 1000 ms.

## 9. Posting
- Facebook: Reel. YouTube: Short, category People & Blogs (22), AI-generated = true, made for kids = false.
- Every reel's copy is SEO-optimised and written to be found in YouTube and Facebook search (owner decision, 28 Nov 2026). Rules below.

### 9.1 Keywords (first, before any copy)
- Pick 1 **primary keyword phrase** and 2–3 **secondary keywords** from the lesson and Description: the words a US viewer would actually type (for example *missing a loved one at Christmas*, *holiday grief*, *hope*, *coming home*, *life lesson*, *self-worth*, *letting go*).
- Prefer specific, emotional, real-life phrases over generic ones. Add the season or holiday (Thanksgiving, Christmas, New Year) when the lesson is about it. US spelling.
- Use the keywords naturally; never stuff or repeat them unnaturally.

### 9.2 YouTube Short title (58 characters or fewer, including `#shorts`)
- Format: `<primary keyword phrase in Title Case> <emoji> <short descriptor> #shorts`. For example `The Light Left On for You 💡 A Story of Hope #shorts`.
- The primary keyword comes first (the start of the title carries the most search weight). One emoji only.

### 9.3 YouTube description (= the Buffer text for the YouTube post)
1. Line 1 (shows in search results): one keyword-rich sentence, for example "A short animated story about hope, coming home and the people who wait for us." + emoji.
2. The lesson, word for word.
3. One engagement question.
4. Channel line: "Lumerious: one animated life lesson every day. Subscribe for daily <theme>."
5. 4–6 hashtags: the first three are the most searchable topic tags (YouTube shows them above the title), then `#lumerious`, and `#shorts` last.

### 9.4 Facebook caption
1. Line 1 (the first ~125 characters show before "See more"): a reflective line that contains the primary keyword, for example "A life lesson about hope and coming home: …".
2. The lesson, word for word.
3. One engagement line (a question, or "Tag someone who…").
4. 3–5 hashtags: one broad (`#lifelessons`), 2–3 specific topic tags, and always `#lumerious`. Avoid only-crowded tags like `#family` or `#love` on their own.

### 9.5 post.md layout
`# NNN — Title`, then **Lesson**, **Keywords** (primary + secondary), **YouTube Shorts title**, **YouTube description**, **Facebook caption**, **Publishing** (thumbnail offset, AI-generated).
