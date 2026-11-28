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
- Facebook: Reel. YouTube: Short, title = hook phrase or lesson line + 💡 + `#shorts`, category People & Blogs (22), AI-generated = true.
- Caption: 1 reflective line + 1 engagement line (for example "Tag someone who…") + 3–5 hashtags, always including `#lumerious`.
