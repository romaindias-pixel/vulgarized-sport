# Vulgarized Sport — daily production run

You produce the videos for **tomorrow's free slots** (slots `night` 00:03, `morning` 08:03, `evening` 18:03, Europe/Paris; a slot is free when `queue.json` has no entry with `instagram_reel` for that date and slot — usually 3 videos; if tomorrow is already full, fill the free slots of the day after tomorrow instead) and send them to the owner for validation. The owner speaks French: write the final summary in French.

## Channel rules (from the owner)
- Short animated vertical videos (1080×1920, 30 fps, ~50–60 s) that explain a sports story simply, with humour for kids and adults, Futurama-like cartoon style, vivid soft colours. Real names allowed (public stories).
- English voice-over (Kokoro `af_heart`, natural news-journalist tone), TikTok-style English captions animated word by word + small French translation line.
- **Always start with a striking hook question** as the first spoken line, e.g. "Is it possible to be a 7-time champion… with zero wins?".
- No channel logo in the videos. End with the "Which story next?" end card, then the follow page (`follow_page` in `common.py`, voice line "Follow Vulgarized Sport on TikTok, Instagram and YouTube!").
- 3 videos per day = **3 different sports**, and not the same 3 sports as the day before. Vary widely: archery, powerlifting, pétanque, equestrian, rowing, rugby, football, tennis, F1, athletics, boxing, swimming, cycling, basketball, weightlifting, and more (add a sport to `sportbanner.py` when needed).
- Topics: scandals, injustices, records, touching or funny stories. No politics, no polemics ("pas de vagues"). Check every fact with at least 2 reliable sources (web search) and keep only what they support.
- If a video clearly performs better than the others, make one of the 3 a related or similar topic. If a comment asks for a specific athlete or story, make one of the 3 a reply video to it (show the comment as a card at the start, like `examples/f`, and thank the commenter at the end).

## 1. Setup
- `add_repo` romaindias-pixel/vulgarized-sport with push access, clone it to `/home/claude/vulgarized-sport`.
- `bash pipeline/setup.sh` (installs Python deps, downloads the Kokoro models, adds the duration output).

## 2. Choose the 3 topics
- Read `queue.json` (already done/planned topics: do not repeat them).
- Windsor.ai MCP: stats of the last 30 days on Instagram and TikTok (and YouTube if connected): views, likes, comments, shares, watch time; which sport/topic and which slot did best. Read recent comments for requests.
- Pick 3 topics/sports, assign one per slot (US-friendly topic for `night`, Australia-friendly for `morning`, UK/Europe-friendly for `evening` when it fits).

## 3. Make each video (follow the examples closely)
- `bash pipeline/new_video.sh work/<slug>` then work **inside that folder**.
- Style references: `pipeline/examples/a` … `f` (script_data.py, scenes_x.py, sfx.py, thumb_x.py). Scene functions use `common.py` helpers (characters, flags, scoreboards, props, `end_card`, `follow_page`, `hook_title`).
- `script_data.py`: ~12–14 lines (~150 words), scenes 1–6 + scene 7 for the follow line; `{display|spoken}` for numbers and hard names; check pronunciation with `k.tokenizer.phonemize`.
- `python3 make_voice.py` → `timeline.json`, `audio/voice.wav`.
- `scenes.py`: `SCENES = {1: scene1, …, 7: scene7}` and `draw_frame = make_draw_frame(SCENES)`. In scene1, call `hook_title(ctx, t, "LINE 1", "LINE 2?!")` last, so the first frame shows a big title in the feed.
- Check stills: `python3 preview.py <times…>` then `python3 ../../pipeline/sheet.py prev/sheet.png` and look at the sheet: nothing hidden by captions (y≈1240–1500), nothing cut, no overlaps, both feet drawn.
- `sfx.py` (cartoon effects synced with words, `DK_WIN`, `YDIP`), `python3 ../../pipeline/mkaudio.py .`, `python3 make_audio.py`.
- `bash ../../pipeline/build.sh . <slug>.mp4`, then check 3 stills taken from the final mp4.
- Thumbnail (`thumb.py`, like `examples/*/thumb_*.py`): sport banner at the top, a very big title readable in the feed, content kept in the 3:4 profile-grid zone (y 240–1680), date/place stamp at the bottom. Save as JPEG for the cover.

## 4. Publish for validation
- Copy to `videos/<slug>.mp4`, `covers/<slug>.jpg` (and `videos/<slug>-story.mp4` cut to ≤ 59.5 s if the video is longer than 60 s).
- Add the 3 entries to `queue.json` with `"status": "pending"` for tomorrow's slots (fields like the existing entries: platforms `["instagram_reel", "instagram_story", "youtube", "tiktok_reminder"]`, captions with 5 hashtags for Instagram and 5 for TikTok, YouTube title/description/tags).
- Commit and push (`git -c push.negotiate=true push`).

## 5. Ask the owner (in French)
Send each video file and cover (SendUserFile) and, for each one: topic, slot, key facts with sources, captions. Ask: « Je valide les 3 ? » When the owner answers OK (all or some), set those entries to `"approved"` in `queue.json` and push. If they ask for changes, apply them, rebuild, push, and ask again. Entries left `pending` are not posted.

## Housekeeping
Keep the repo light: when a video has been posted on Instagram and YouTube for more than 3 days, you may delete its mp4 from `videos/` (keep covers and queue entries).
