# Lumerious — Project Playbook (end to end)

> **Format change, 8 Dec 2026 (owner approved):** Lumerious moved from the Kaia text-block reel (v1) to the **Quote format**: a calm scene with one gentle action and one plain line. `STYLE_GUIDE.md`, `prompts/gemini_prompt_template.md`, `tools/build_quote_reel.py` and `CLAUDE.md` describe it and win over anything older below. Reasons: viewers could not read a long lesson and watch the action at once; quotes must be understood in one second; the text should feel part of the scene. Reels 001–021 used v1; 022, 023 and 025 were prompted in v1 and are not produced.

Last updated: 28 Nov 2026. This file explains the whole Lumerious reel system: what it is, who does what, every step, every rule, and why each decision was made.
Companion files: `STYLE_GUIDE.md` (the locked look), `CLAUDE.md` (short rules for Claude), `prompts/gemini_prompt_template.md`, `tools/build_reel.py`.

---

## 1. What Lumerious is
- A page that shares **life lessons as short animated reels** featuring one recurring character, **Kaia**.
- Audience: **United States**, millennials and Gen Z (about 24–45). Lessons are built around everyday American objects and moments (holidays, school, small towns, road trips, sports, family).
- Platforms: **Facebook Reels** (Lumerious page) and **YouTube Shorts** (Lumerious channel). Instagram can be added later when a Lumerious Instagram is connected in Buffer.
- Output: **2 reels per day**, each about 15.5 s, 9:16 vertical.

## 2. Accounts and IDs
| Item | Value |
|---|---|
| GitHub repo (public) | `databitlocker-max/Lumerious-reels` (branch `main`) |
| Buffer organization | "My organization", `6b08675e04b6403758bb1971`, free plan (3 channels, 10 scheduled posts max) |
| Lumerious Facebook page | `6b0a90de8541f09ecbd07008` |
| Lumerious YouTube channel | `6b0a91c58541f09ecbd07694` |
| Impacting You Facebook page | `6b086ab28541f09ecbb2ce50`: a **separate project**; never post Lumerious content there |
| Daily scheduled task | "Lumerious daily reel prompts", 8:34 AM IST every day |
| Video hosting for Buffer | `https://raw.githubusercontent.com/databitlocker-max/Lumerious-reels/main/reels/<NNN_slug>/<NNN_slug>.mp4` |

## 3. Who does what
| Step | Owner (you) | Claude |
|---|---|---|
| Content plan | Approves the lesson list | Writes lessons (`lessons.xlsx`) |
| Video generation | Pastes the prompt into **Gemini (Veo)** with Kaia's reference image, uploads the clip | Writes the Gemini prompt |
| Editing | — | Builds the reel with the locked template, checks it |
| Approval | Says **"approved"** (or asks for changes) | Never publishes without it |
| Publishing | — | Saves to GitHub, schedules in Buffer |

Why Gemini does the animation: we tested Hugging Face video tools (Wan 2.2). Quality and character consistency were clearly below Gemini/Veo, the free quota ran out after one clip, and no connector offered Veo-quality animation. So Gemini makes the clip and Claude does everything else.

## 4. Repository layout
```
CLAUDE.md                     short working rules (loaded automatically by Claude)
PROJECT_PLAYBOOK.md           this file
STYLE_GUIDE.md                the locked look: format, text, thumbnail, timing
lessons.xlsx                  content plan: Sr No | Life Lesson | Description (100 lessons)
progress.json                 last_prompted, posting slots, channel ids, status of every reel
prompts/gemini_prompt_template.md
tools/build_reel.py           one-command reel builder
brand/character/              kaia_reference_front.png, kaia_character_sheet.png
brand/fonts/                  Lora (variable, regular + italic), SIL OFL
reels/NNN_slug/               source_gemini.mp4, spec.json, NNN_slug.mp4, cover.png, post.md
```
`reels/000_left-on-kitchen-light` is the approved reference reel (test, not in the list). Lesson Sr No N → folder `NNN_slug` (for example `001_empty-place-setting`).

## 5. The daily cycle
### 5.0 On-demand prompts ("next")
Gemini generations are limited, so the owner can ask for prompts one at a time. "next" means: send the Gemini prompt for the next Sr No after `last_prompted`, update `progress.json`, commit, push. The resulting reel goes through edit → approval → publish exactly as below and takes the next free slot after the latest scheduled reel.

### 5.1 Prompts (automatic, 8:34 AM IST)
1. The scheduled task clones the repo and reads `CLAUDE.md`, `STYLE_GUIDE.md`, `progress.json`, `lessons.xlsx`.
2. It takes the **next two Sr Nos** after `last_prompted`.
3. For each, it fills the Gemini template: setting, 4 beats (arrive → notice → realise → calm hold), lighting, ambient sound. Locked lines stay word for word.
4. It sends both prompts (labelled by Sr No) and Kaia's reference image, with a push notification.
5. It updates `progress.json` (`last_prompted`, status `prompt_sent`), then commits and pushes.

### 5.2 Gemini (you)
- Open Gemini → video generation → attach `kaia_reference_front.png` → paste the prompt → download the 10 s clip.
- Upload each clip into that day's chat (say which lesson it is if not obvious).

### 5.3 Edit (Claude)
1. Copy the clip to `reels/NNN_slug/source_gemini.mp4`.
2. Write `spec.json`, the only per-reel input:
```json
{
  "id": "001", "slug": "empty-place-setting", "title": "The Empty Place Setting",
  "source": "source_gemini.mp4",
  "hook": [[["Who is this", 0]], [["plate for?", 1]]],
  "lesson_a": [[["At the holiday table, some families", 0]], [["still set ", 0], ["a plate", 1], [" for the one", 0]], [["who's far away.", 0]]],
  "lesson_b": [[["Missing someone is just love", 0]], [["that hasn't found ", 0], ["its way home", 1], [" yet.", 0]]],
  "cover_time": 4.2, "cover_x": 0.75, "shift": 510
}
```
   - Each line is a list of `[text, accent]` segments; `accent = 1` means amber italic.
   - `hook`: 3–6 word curiosity question, 2 lines, the key scene word in amber.
   - `lesson_a` = first sentence (50 px), `lesson_b` = the rest (44 px). Lines of 22–30 characters, broken at natural pauses, 1–2 amber accents in total. The lesson words are never changed.
   - `cover_time`: second in the source clip with the clearest emotional face (and, ideally, the key object). `cover_x` (0–1): horizontal crop position for the cover. `cover_zoom`: default 1.2.
   - `shift` (optional, 440–520, default 440): lower the picture if her head rises into the text or signature. This is the **only** per-reel layout adjustment allowed (owner-approved 28 Nov 2026).
3. Run `python3 tools/build_reel.py reels/NNN_slug/spec.json`. It prints the video path, duration and `thumbnail_offset_ms`.
4. Check frames at about 0.5 s, 4 s, 9 s, 12–14 s and the end: text readable, never over her head or hair, signature clear, cover clean. If anything touches, raise `shift` or adjust the line breaks or cover, then rebuild.
5. Write `post.md`, SEO-optimised, following STYLE_GUIDE.md §9 exactly: keywords (1 primary + 2–3 secondary, what US viewers search), YouTube Short title (58 characters or fewer, primary keyword first, ends with `#shorts`), YouTube description (keyword line, lesson, question, channel line, 4–6 hashtags), Facebook caption (keyword-rich first line, lesson, engagement line, 3–5 hashtags including `#lumerious`), thumbnail offset, AI-generated = yes.
6. Send the reel, `cover.png` and the post copy to the owner for approval.

### 5.4 Publish (Claude, only after "approved")
1. Commit and push the reel folder (Buffer needs the public raw GitHub URL).
2. Buffer `create_post` twice, `schedulingType: automatic`, `mode: customScheduled`, `dueAt` = next free slot:
   - Facebook: `metadata.facebook.type = "reel"`, text = the Facebook caption from `post.md`.
   - **Facebook thumbnail (always, owner rule 1 Dec 2026):** the Facebook post must carry the cover as its thumbnail: video asset `metadata.thumbnailOffset` = the build's value (cover frame) and `metadata.title` = the reel title. After `create_post`, `get_post` the Facebook post and confirm `assets[0].video.thumbnailOffset` is set and the `thumbnail` URL shows the cover; if not, `edit_post` to fix it before confirming. Also send `cover.png` with the confirmation so the owner can set it as the Reel cover in Meta Business Suite if Facebook ignores the offset.
   - YouTube: text = the YouTube description from `post.md`; `metadata.youtube = {type: "short", title, categoryId: "22", isAiGenerated: true, madeForKids: false, privacy: "public"}`.
   - Video asset: raw GitHub URL, `thumbnailOffset` from the build (15200 ms for a 15.5 s reel).
3. Posting slots (IST): **07:30** (= 9:00 PM US Eastern, previous evening) and **22:30** (= 12:00 PM US Eastern). Fill in Sr No order. Keep Buffer under 10 scheduled posts.
4. Update `progress.json` (status `scheduled`, time, Buffer post ids), then commit, push, and confirm with a table (IST and US Eastern).

## 6. Locked look: summary and reasons (full spec in STYLE_GUIDE.md)
| Decision | Value | Why |
|---|---|---|
| Aspect ratio | 9:16, 1080×1920, 30 fps | Native for Reels and Shorts; no bars. |
| Pace | Gemini clip slowed to 2/3 speed with motion interpolation (10 s → 15 s) | Raw clips felt rushed; slowing gives natural walking and acting and time to read. Interpolation keeps it smooth. |
| Length | about 15.5 s | Enough reading time for about 30 words; short enough for rewatches. |
| Picture shift | 440 px down (up to 520) | Frees the top for text, keeps text clear of feed crops (4:5 / 3:4), and frames out the Gemini mark. |
| Font | Lora serif, Medium (text) / SemiBold (hook) | Literary, calm, sincere; stands out from loud sans-serif pages. Medium survives compression. |
| Sizes | Hook 94 px, sentence A 50 px, sentence B 44 px, signature 24 px | Phone-readable at arm's length; size sets the reading order. |
| Colours | Warm white `#FFFAF2`, soft `#F0E9DE`, lamp amber `#FFC670` italics | Warm white matches cinematic light; amber ties key words to the light in the scene and is the brand signature. |
| Readability | Soft shadow + dark top gradient, no boxes | Readable without covering the picture. |
| Motion | Lines fade in with a 12 px rise, staggered | Guides the eye; calm, matches the video. |
| Opening | Hook text over moving footage from frame 0 (no still frame) | Feeds autoplay; motion plus a question stops the scroll, and nobody waits. |
| Ending | Lesson fades, then a 0.7 s dissolve into the designed cover | The cover becomes the thumbnail on every platform, and the loop ends on the question and replays into the answer. |
| Signature | "— LUMERIOUS", letter-spaced small caps under the text | Reads as the author's credit, not a watermark. |
| Sound | Gemini ambient only, −16 LUFS, no music | Calm; the owner can add a trending sound in the app. |
| AI disclosure | YouTube `isAiGenerated: true` | Honest labelling; the Gemini mark is framed out. |

## 7. Gemini prompt rules (template in `prompts/`)
- Always attach Kaia's reference image. The character block is word for word.
- **Top 35% of the frame stays empty**, her head never above 40% from the top, locked or very slow camera, no cuts.
- 4 slow natural beats; the key object is visible in beats 2–4; beat 4 is an emotional face (cover candidate).
- No text, captions or logos in the video. Ambient audio only, no music or dialogue.

## 8. Content plan
- `lessons.xlsx`: 100 original lessons (28 Nov 2026), format `The [Object]: sentence. lesson.` + scene description.
- Two sentences, about 19–30 words, so they fit the template. None reuse the objects in the owner's earlier 200-lesson list.
- Used strictly in Sr No order, two per day (about 50 days). When the list runs out, the task tells the owner.

## 9. Status (28 Nov 2026)
| # | Reel | Status |
|---|---|---|
| 000 | The Left-On Kitchen Light | Scheduled 28 Nov 22:30 IST (FB + YT) |
| 001 | The Empty Place Setting | Scheduled 29 Nov 07:30 IST (FB + YT) |
| 002–003 | Next | Prompts on 29 Nov at 8:34 AM IST |
`progress.json` is the live source of truth.

## 10. Troubleshooting
| Problem | Fix |
|---|---|
| Text or signature touches her head or hair | Raise `shift` (max 520) or pick a different `cover_time`. Never shrink or move the text. |
| Gemini clip is not 10 s | The builder scales automatically (main = clip × 1.5, max 18 s). Check frames. |
| Gemini mark visible | The shift frames it out; if not, raise `shift`. |
| Kaia looks off-model | Ask the owner to regenerate in Gemini with the reference image attached. |
| Buffer rejects the video | Make sure the folder is pushed and the raw URL opens; repo must stay public. |
| Buffer limit reached | The free plan holds 10 scheduled posts; wait for some to publish or upgrade. |
| Push to GitHub fails | Use `git -c push.negotiate=true push origin main`; pull with rebase first. |
| Want to change the look | Only with the owner's explicit approval; update STYLE_GUIDE.md and build_reel.py together and rebuild reel 000 to compare. |
