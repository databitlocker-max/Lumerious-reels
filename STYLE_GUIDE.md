# Lumerious — Locked Reel Style Guide (Quote format, adopted 8 Dec 2026)

This is the Lumerious identity. Every reel must follow it exactly so the audience recognises a Lumerious reel before reading the name.
Reference reel: `reels/024_toolbox/024_toolbox_quote.mp4` (approved by the owner on 8 Dec 2026).
Builder: `tools/build_quote_reel.py` with `"text_style": "natural"`. Do not change these values per reel.
The old Kaia text-block format (v1, `tools/build_reel.py`) is retired; reels 001–021 used it.

Why: viewers could not read a long lesson and watch the action at the same time. Now there is one simple line to read and one gentle action to watch, in separate parts of the frame.

## 1. Format
| Item | Value |
|---|---|
| Aspect ratio / size | 9:16, 1080 × 1920 |
| Frame rate | 30 fps (clip slowed to about 0.6×, in-between frames interpolated) |
| Length | 12 s (`calm_start` to `calm_end` of the Gemini clip, usually 0 → 7.2 s, stretched to 12 s) |
| Encode | H.264 High, CRF 19, max 9 Mbit/s (keeps the file well under GitHub's 100 MB limit), AAC 192 kbps, −15 LUFS |
| Platforms | Facebook Reels, YouTube Shorts |

## 2. Scene
- A calm, warm, everyday place with one key object. Kaia is optional; people may be shown only by hands, arms or from behind.
- ONE gentle action (for example hands fixing, folding, wrapping, setting a plate). No cuts, no fast moves.
- The action and key object stay in the lower half. The top 35 % is calm negative space (ceiling, sky, wall) for the text.
- Gemini clip framing: scaled to 1220 × 2170, cropped from the top (this frames out the Gemini mark at the bottom), slow 3.5 % push-in.
- Grade: brightness +0.01, contrast 1.03, saturation 1.08, gamma 1.04, highlights capped at 0.86 (soft dim for text), light unsharp.

## 3. Text (one line, said simply)
| Element | Font | Size | Colour |
|---|---|---|---|
| Set-up lines | Lora Medium | 74 px | warm cream `#FFF4E2` at 93 % |
| Payoff lines | Lora SemiBold Italic | 78 px | warm amber `#FFD08C` at 94 % |
| Signature | Lora Medium, spaced caps "L U M E R I O U S" | 26 px | cream at 67 % |

- Centred, block centre at y 500, line step 94 px, 2–4 lines. (Moved down from 330 on 9 Dec 2026, owner request: at 330 the first lines were cut off in the Facebook 4:5 feed crop, which shows only y 285–1635. At 500 the whole line sits inside it.) Signature 18 px under the last line.
- No outline. Soft warm glow shadow (blur 14). Text blurred 0.7 and under the same film grain as the video, so it sits in the scene.
- Fades in from 0.3 s over 1.2 s, drifts up 14 px across the reel, and stays to the end.

## 4. Writing the line
- Plain, everyday US English that is understood in one second. No riddles, no metaphors to decode.
- A set-up and a payoff, for example: "Dad never said / “I love you.” / *He just fixed / everything.*"
- 6–12 words in total. The payoff (amber italic) is the emotional point.
- It must match what the viewer sees in the scene.

## 5. Music
`brand/music/lumerious_theme.wav` (original, owned), from 8.3 s, fade in 0.4 s, fade out over the last 1.2 s. No clip audio.

## 6. Cover / thumbnail
The middle frame (6 s) with the line on screen, saved as `cover_quote.png`. Buffer thumbnail offset = 6000 ms.

## 7. Check before sending for approval
Frames at 0.8, 4, 8 and 11.3 s: the text must never touch the action, a head or a hand; the Gemini mark must be out of frame; the file must be under 100 MB.

## 8. Posting
- Facebook: Reel. YouTube: Short, category People & Blogs (22), AI-generated = true, made for kids = false.
- Every reel's copy is SEO-optimised and written to be found in YouTube and Facebook search (owner decision, 28 Nov 2026). Rules below.

### 8.1 Keywords (first, before any copy)
- Pick 1 **primary keyword phrase** and 2–3 **secondary keywords** from the lesson and Description: the words a US viewer would actually type (for example *missing a loved one at Christmas*, *holiday grief*, *hope*, *coming home*, *life lesson*, *self-worth*, *letting go*).
- Prefer specific, emotional, real-life phrases over generic ones. Add the season or holiday (Thanksgiving, Christmas, New Year) when the lesson is about it. US spelling.
- Use the keywords naturally; never stuff or repeat them unnaturally.

### 8.2 YouTube Short title (58 characters or fewer, including `#shorts`)
- Format: `<primary keyword phrase in Title Case> <emoji> <short descriptor> #shorts`. For example `The Light Left On for You 💡 A Story of Hope #shorts`.
- The primary keyword comes first (the start of the title carries the most search weight). One emoji only.

### 8.3 YouTube description (= the Buffer text for the YouTube post)
1. Line 1 (shows in search results): one keyword-rich sentence, for example "A short animated story about hope, coming home and the people who wait for us." + emoji.
2. The lesson, word for word.
3. One engagement question.
4. Channel line: "Lumerious: one animated life lesson every day. Subscribe for daily <theme>."
5. 4–6 hashtags: the first three are the most searchable topic tags (YouTube shows them above the title), then `#lumerious`, and `#shorts` last.

### 8.4 Facebook caption
1. Line 1 (the first ~125 characters show before "See more"): a reflective line that contains the primary keyword, for example "A life lesson about hope and coming home: …".
2. The lesson, word for word.
3. One engagement line (a question, or "Tag someone who…").
4. 3–5 hashtags: one broad (`#lifelessons`), 2–3 specific topic tags, and always `#lumerious`. Avoid only-crowded tags like `#family` or `#love` on their own.

### 8.5 post.md layout
`# NNN — Title`, then **Lesson**, **Keywords** (primary + secondary), **YouTube Shorts title**, **YouTube description**, **Facebook caption**, **Publishing** (thumbnail offset, AI-generated).
