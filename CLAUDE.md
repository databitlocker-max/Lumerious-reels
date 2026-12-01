# Lumerious reels — working rules for Claude

Lumerious is a page that shares one life lesson per day as a short animated reel featuring the character Kaia.
**Always follow `STYLE_GUIDE.md` exactly.** Consistency of video, text and thumbnail is the brand identity. Never change fonts, sizes, colours, positions, timing or grade per reel. Only the clip, hook, lesson lines and cover moment change.

## Files
- `PROJECT_PLAYBOOK.md`: the full end-to-end logic, IDs, decisions and troubleshooting. Read it when anything is unclear.
- `lessons.xlsx`: the content plan (columns: Sr No, Life lesson, Description). Added by the owner.
- `progress.json`: the last Sr No that has a prompt sent, posting slots, channel ids, and the status of each reel.
- `prompts/gemini_prompt_template.md`: the locked Gemini prompt.
- `tools/build_reel.py`: builds a reel from `reels/<NNN_slug>/spec.json` + the Gemini clip. Run it, never hand-edit a reel.
- `brand/`: Kaia reference images and the Lora fonts.
- `reels/NNN_slug/`: `source_gemini.mp4`, `spec.json`, the final `NNN_slug.mp4`, `cover.png`, `post.md`.

## On-demand mode (owner's Gemini generations are limited)
When the owner says **"next"** (or asks for the next prompt): take the next Sr No after `last_prompted`, send ONE Gemini prompt for it (step 1 format), set `last_prompted` to it, commit and push. When the clip arrives, do steps 2 and 3 as usual: build, send for approval, then save and schedule it into the next free posting slot (07:30 / 22:30 IST, in Sr No order, after the latest scheduled reel in `progress.json`). Never skip or repeat a lesson.

## Daily workflow
1. **Prompts (scheduled, about 9:00 AM IST). Two reels per day.** Read `progress.json` and `lessons.xlsx`. Take the next TWO Sr Nos after `last_prompted` (reel folder id = Sr No as three digits, e.g. `001_empty-place-setting`). Write one Gemini prompt per lesson. Write the Gemini prompt from the template (fill the setting and the 4 beats from the Description). Send it to the owner with SendUserMessage, ready to copy, and remind them to attach `brand/character/kaia_reference_front.png`. Set `last_prompted` to the second Sr No, mark both `prompt_sent`, then commit and push. If the list is finished, tell the owner instead.
2. **Edit (when the owner uploads the Gemini clip).** Copy it to `reels/NNN_slug/source_gemini.mp4`. Write `spec.json`:
   - hook: 3–6 word curiosity question, 2 lines, key scene word in amber;
   - lesson_a: the first sentence of the lesson; lesson_b: the rest; line breaks at natural pauses, 22–30 characters;
   - cover_time: the source-clip second with the clearest emotional face plus the key object.
   Run `python3 tools/build_reel.py reels/NNN_slug/spec.json`. Check frames at 0.5 s, 4 s, 9 s, 14 s and the end: the text must not overlap her head and must be readable. Fix the spec if not. Send the video and `cover.png` to the owner for approval. Write `post.md`, SEO-optimised per `STYLE_GUIDE.md` §9 (keywords, YouTube title, YouTube description, Facebook caption).
3. **Publish (only after the owner says "approved").** Commit the reel folder and push to `main`. Schedule with Buffer (organization "My organization", `6b08675e04b6403758bb1971`):
   - Lumerious Facebook page `6b0a90de8541f09ecbd07008`: `metadata.facebook.type = reel`. **Always add the thumbnail on Facebook:** video asset `thumbnailOffset` (cover frame) + `title`, then `get_post` to verify the thumbnail is set before confirming (see PROJECT_PLAYBOOK §5.4).
   - Lumerious YouTube `6b0a91c58541f09ecbd07694`: `metadata.youtube` type `short`, title from `post.md`, categoryId `22`, isAiGenerated `true`.
   - Video URL: `https://raw.githubusercontent.com/databitlocker-max/Lumerious-reels/main/reels/NNN_slug/NNN_slug.mp4`; `thumbnailOffset` = the value printed by the build script.
   - Posting slots: `progress.json` → `posting_times_ist` (07:30 and 22:30 IST). Give each approved reel the next free slot, in Sr No order. Buffer's free plan holds at most 10 scheduled posts.
   - Facebook text = the Facebook caption in `post.md`; YouTube text = the YouTube description in `post.md`; the YouTube title is the SEO Short title (58 characters or fewer, primary keyword first, ending in `#shorts`).
   Never publish without the owner's explicit approval of that day's reel. Do not post to the "Impacting You" page.
   Mark the reel `scheduled` in `progress.json`, then commit and push.
