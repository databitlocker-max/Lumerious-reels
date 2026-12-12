# Lumerious — Locked Reel Style Guide (Story Cards format, locked 11 Dec 2026)

This is the Lumerious identity. Every reel must follow it exactly.
Reference reel: `reels/028_vending-machine/028_vending-machine_story.mp4` (Milo, approved 13 Dec 2026). Music, voice, speaking style and narration rules were locked on 11 Dec 2026 (first used on `reels/025_mixtape/`).
Build: `python3 tools/build_story_reel.py reels/NNN_slug` (after `bash tools/setup_voice.sh` once per session). Never hand-edit a reel.
Retired: the Quote format (8–10 Dec 2026, Gemini clip + one line, `tools/build_quote_reel.py`) and the Kaia v1 format (001–021).

Why: Gemini video was unreliable. Five still illustrations, one connected sentence across them, a warm narrator who talks to the viewer, and soft music feel human and are fully repeatable.

## 1. Format
| Item | Value |
|---|---|
| Size | 9:16, 1080 × 1920, 30 fps |
| Cards | exactly 5 stills. Durations 3.6, 3.6, 3.6, 3.6, 5.4 s (4 beats each, 6 on the last) = 19.8 s. Never change. |
| Motion | slow 5.5 % push-in per card, 0.6 s soft cross-fade, drifting warm dust, light film grain, soft vignette, fade in 0.5 s / out 0.8 s |
| Encode | H.264 High CRF 19 (max 9 Mbit/s), AAC 192 kbps, −14 LUFS |
| Cover | card 5 with its text on screen; `cover_cards.png`; thumbnail offset = printed by the build (16400 ms) |

## 2. Images (made by the owner in Gemini, 13 Dec 2026; Claude preps, builds and checks them)
- Soft 3D clay-and-felt render, warm cinematic light, shallow depth of field, midnight navy + warm amber, film grain, cosy, nostalgic, hopeful. US setting.
- **Framing (owner-approved fixes, 13 Dec 2026):** the top 40 % is a plain DARK wall (midnight navy or deep warm brown, never light or peach) so the cream text stays crisp; Milo and every important object stay between 42 % and 80 % of the frame height (Reels buttons cover the bottom 15 %); no tall object rises above 38 %. No text, letters or numbers in the images.
- Card 1 shows Milo's FACE (the hook), never his back. Other people stay faceless (hands, from behind).
- The 5 images tell one tiny story: 1 the place + Milo's face · 2 the person/problem · 3 the action · 4 the loving detail · 5 the result.
- `python3 tools/prep_cards.py reels/NNN_slug` shifts every card up 90 px (removes empty wall at the top, extends the floor) before the build. Per card only `x` and `fy` may be set. If the text touches an object, re-break that card's lines (1–3 lines per card), never change fonts or sizes.
- Prompts: `prompts/gemini_milo_cards_template.md`. Reference reels: `reels/028_vending-machine/` (night), `reels/027_locker-combination/` (day).

### 2.1 The Lumerious character: Milo (LOCKED by the owner, 13 Dec 2026)
- His name is **Milo**. He replaces Deep, the beanie kid (11 Dec 2026; Deep stays in `brand/character/deep/` and reels 025/026). Lumi the lantern was tried and not chosen.
- Star of all 5 cards in every reel.
- Fixed look, word for word in every image prompt: "a small gentle child with a big round smooth bald head and ONE single small dark-brown curl of hair on top, large dark glossy eyes with tiny highlights, soft rosy cheeks, tiny nose, small ears, a gentle small smile. Thick hand-knitted mustard-amber scarf with fringe, navy fleece zip jacket with ONE small gold star on the left chest, cream knit sweater under it, charcoal trousers, navy sneakers with cream soles." The scarf is the brand amber. Style: "soft 3D clay-and-felt render".
- Reference: attach `brand/character/milo_reference_3d.png` in Gemini with the master prompt. If Milo drifts (curl, scarf or star missing or on the wrong side), re-attach it and add "Keep Milo exactly as the sheet". (`milo_alt_3d.png` is the unused felt-style alternative.)
- Original Lumerious character. Never copy or imitate another page's or studio's characters.

## 3. On-screen text
| Element | Font | Size | Colour |
|---|---|---|---|
| Lines | Lora Medium | 74 px | warm cream `#FFF4E2` |
| Payoff (last line of card 5) | Lora SemiBold Italic | 84 px | warm amber `#FFD08C` |
| Signature (card 5 only) | Lora Medium, "L U M E R I O U S" | 26 px | cream, 67 % |
- Centred, block centre y 470, line step 98 px, 1–3 lines per card. Soft warm glow shadow, slight blur, under the grain. Fades in 0.25–0.95 s with a 14 px rise.
- Must never touch an object, a head or a hand (check every card).

### Writing the on-screen text (STYLE_GUIDE §3 rule)
- Cards 1–4 are ONE connected sentence that opens with a relatable hook ("Remember when someone / waited by the radio for hours, / just to record your favorite song, / and drew a tiny heart on the label?").
- Card 5 = a short set-up in cream + the amber payoff ("Some people never say “you matter.” / *They just show it.*").
- Plain everyday US English, about 25–32 words total, each card readable in under 2 seconds, matching its image.

## 4. Music (LOCKED)
`brand/music/lumerious_cards_theme.wav` ("Ambient Glow + soft piano pulse": E♭ major, 66.7 BPM, warm pads, soft muffled piano on every beat, original and owned; source `brand/music/compose_cards_theme.py` variant 44). Used unchanged on every reel; ducked about 40 % under the voice. No chimes, no high or sudden notes.

## 5. Voice (LOCKED): Bella
- Kokoro-82M (Apache-2.0, free, commercial use allowed), voice `af_bella`, speed 1.04. Set up with `tools/setup_voice.sh`.
- Mix chain (in `tools/voiceover_mix.py`, do not change): high-pass 80 Hz, light warmth, softened sibilance, small room, quiet room tone, soft breath before a new thought, music ducking, final −14 LUFS.

## 6. Speaking style and narration (LOCKED) — `narration.json`
Bella does NOT read the screen. She talks to one viewer like a warm friend sharing a memory, so they feel connected.
- **Card 1: a personal hook to the viewer**, short and warm, e.g. "Hey… do you remember this?"
- **Cards 2–4: retell the on-screen line in fuller, spoken words and add ONE small emotional or sensory detail** the screen does not show ("…for hours, just waiting…", "…so they wouldn't miss your song.", "…Just for you.").
- **Card 5: say the payoff close to the screen words, then add a short personal echo** that turns it to the viewer ("Some people will never say, you matter. They just show you. Every single time.").
- Second person ("you"), contractions, simple words, ellipses ("…") for natural pauses. Never contradict the screen; same meaning, never a different story. No hashtags, no page name, no call to action.
- Length: 40–50 spoken words. Each card's line must end by about 0.3 s after the next card starts; the last line must end by 19.3 s. The build prints the timings: if a line overruns, shorten its words (never change the speed).
- Format: `[[card_index 0-4, "text", 0], ...]`; a second sentence on the same card uses `-1` as the third value.

## 7. Check before sending for approval
Frames in the middle of each card (1.8, 5.4, 9.0, 12.6, 17.5 s): text clear of every object, head and hand; text readable; narration timings inside the limits; file under 100 MB.

## 8. Posting
- Facebook: Reel. YouTube: Short, category People & Blogs (22), AI-generated = true (AI images and AI voice), made for kids = false.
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
`# NNN — Title`, then **Lesson**, **On-screen text**, **Narration**, **Keywords** (primary + secondary), **YouTube Shorts title**, **YouTube description**, **Facebook caption**, **Publishing** (thumbnail offset, AI-generated).
