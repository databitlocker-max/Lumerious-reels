# Lumerious reels — working rules for Claude

Lumerious is a page that shares one life lesson per day as a short reel. **Since 11 Dec 2026 every reel uses the Story Cards format** (reference: `reels/025_mixtape/`): 5 warm storybook stills, one connected sentence across them in Lora serif, the LOCKED music `brand/music/lumerious_cards_theme.wav`, and the LOCKED narrator Bella (Kokoro `af_bella`, speed 1.04) who talks to the viewer instead of reading the screen (STYLE_GUIDE §5–6). Every reel stars **Milo**, the locked 3D character (STYLE_GUIDE §2.1; he replaced Deep on 13 Dec 2026).
**Always follow `STYLE_GUIDE.md` exactly.** Music, voice, speaking style, narration rules, card timing, fonts, sizes, colours and positions are locked. Per reel only the 5 images, the on-screen text, `narration.json` and the per-card `x`/`fy` crop change.
Build: `bash tools/setup_voice.sh` once per session, then `python3 tools/build_story_reel.py reels/NNN_slug` (needs card1–5.png, spec_cards.json like 025's, narration.json). Images: the owner generates the 5 images in Gemini from `prompts/gemini_milo_cards_template.md` (master prompt + 5 scenes, attach `brand/character/milo_reference_3d.png`); save them as `src_card1..5.png`, run `python3 tools/prep_cards.py reels/NNN_slug` (safe-zone shift), then the build. Reference: `reels/028_vending-machine/`. The Gemini/Quote workflow steps below are retired where they conflict.

## Files
- `PROJECT_PLAYBOOK.md`: the full end-to-end logic, IDs, decisions and troubleshooting. Read it when anything is unclear.
- `lessons.xlsx`: the content plan (columns: Sr No, Life lesson, Description). Added by the owner.
- `progress.json`: the last Sr No that has a prompt sent, posting slots, channel ids, and the status of each reel.
- `prompts/gemini_prompt_template.md`: the locked Gemini prompt (Quote format). The old Kaia prompt is `gemini_prompt_template_v1_kaia.md`.
- `tools/build_quote_reel.py`: builds a reel from `reels/<NNN_slug>/spec_quote.json` + the Gemini clip. Run it, never hand-edit a reel. (`tools/build_reel.py` is the retired v1 builder.)
- `brand/`: Lora fonts, `music/lumerious_theme.wav` (original, owned), Kaia reference images.
- `reels/NNN_slug/`: `scene_gemini.mp4`, `spec_quote.json`, the final `NNN_slug_quote.mp4`, `cover_quote.png`, `post.md`.

## On-demand mode (owner's Gemini generations are limited)
When the owner says **"next"** (or asks for the next prompt): take the next Sr No after `last_prompted`, send ONE Gemini prompt for it (step 1 format), set `last_prompted` to it, commit and push. When the clip arrives, do steps 2 and 3 as usual: build, send for approval, then save and schedule it into the next free posting slot (ONE reel per day, single slot 07:30 IST, the first date after the latest scheduled reel in `progress.json`). Never skip or repeat a lesson.

## Daily workflow
1. **Prompts (scheduled, about 9:00 AM IST). ONE reel per day, never two (owner rule 13 Dec 2026).** Read `progress.json` and `lessons.xlsx`. Take the next ONE Sr No after `last_prompted` (reel folder id = Sr No as three digits, e.g. `001_empty-place-setting`). Write one Gemini prompt for the lesson. Write the Gemini prompt from the template (one key object, one gentle action, calm first 2 s, top 35 % empty) and the planned on-screen line. Send it to the owner with SendUserMessage, ready to copy, and tell them to attach nothing in Gemini. Set `last_prompted` to that Sr No, mark it `prompt_sent`, then commit and push. If the list is finished, tell the owner instead.
2. **Edit (when the owner uploads the Gemini clip).** Copy it to `reels/NNN_slug/scene_gemini.mp4`. Write `spec_quote.json` like `reels/024_toolbox/spec_quote.json`:
   - lines: the plain set-up and amber payoff (STYLE_GUIDE §4), 2–4 lines, payoff segments flagged 1;
   - calm_start / calm_end: the clip stretch to use (usually 0 → 7.2 s), so the action plays at about 0.6× over 12 s;
   - keep size 74, y_center 500 (feed-safe, since 9 Dec 2026), step 94, text_style "natural", music and music_start as in 024.
   Run `python3 tools/build_quote_reel.py reels/NNN_slug/spec_quote.json`. Check frames at 0.8, 4, 8 and 11.3 s (STYLE_GUIDE §7): the text must never touch the action, a head or a hand, and the file must be under 100 MB. Fix the spec if not. Send the video and `cover_quote.png` to the owner for approval. Write `post.md`, SEO-optimised per `STYLE_GUIDE.md` §8 (keywords, YouTube title, YouTube description, Facebook caption).
3. **Publish (only after the owner says "approved").** Commit the reel folder and push to `main`. Schedule with Buffer (organization "My organization", `6b08675e04b6403758bb1971`):
   - Lumerious Facebook page `6b0a90de8541f09ecbd07008`: `metadata.facebook.type = reel`. **Always add the thumbnail on Facebook:** video asset `thumbnailOffset` (cover frame) + `title`, then `get_post` to verify the thumbnail is set before confirming (see PROJECT_PLAYBOOK §5.4).
   - Lumerious YouTube `6b0a91c58541f09ecbd07694`: `metadata.youtube` type `short`, title from `post.md`, categoryId `22`, isAiGenerated `true`.
   - Video URL: `https://raw.githubusercontent.com/databitlocker-max/Lumerious-reels/main/reels/NNN_slug/NNN_slug_quote.mp4`; `thumbnailOffset` = the value printed by the build script (6000). Buffer's free plan does not allow a first comment: put the engagement question in the caption, and give the owner the pinned comment to add by hand.
   - Posting slots: `progress.json` → `posting_times_ist` (07:30 IST only). Give each approved reel the next free date, in Sr No order; never two on one date. Buffer's free plan holds at most 10 scheduled posts.
   - Facebook text = the Facebook caption in `post.md`; YouTube text = the YouTube description in `post.md`; the YouTube title is the SEO Short title (58 characters or fewer, primary keyword first, ending in `#shorts`).
   Never publish without the owner's explicit approval of that day's reel. Do not post to the "Impacting You" page.
   Mark the reel `scheduled` in `progress.json`, then commit and push.
