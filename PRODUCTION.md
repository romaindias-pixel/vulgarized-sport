# Vulgarized Sport — daily production run

You produce the videos for **tomorrow's free slots** (slots `morning` 08:03, `afternoon` 14:03, `evening` 18:03, `night` 21:03, Europe/Paris; a slot is free when `queue.json` has no entry with `instagram_reel` for that date and slot, ignoring entries with `"status": "rejected"` — usually 4 videos; if tomorrow is already full, fill the free slots of the day after tomorrow instead) and send them to the owner for validation. The owner speaks French: write the final summary in French.

## Channel rules (from the owner)
- Short animated vertical videos (1080×1920, 30 fps, ~50–60 s) that explain a sports story simply, with humour for kids and adults, Futurama-like cartoon style, vivid soft colours. Real names allowed (public stories).
- English voice-over (Kokoro `af_heart`, natural news-journalist tone), TikTok-style English captions animated word by word + small French translation line.
- **Retention first.** The first question must make the viewer think « WOW, what happened?! »: something that sounds impossible, out of the ordinary, e.g. "Is it possible to finish a marathon… 54 years after starting it?" or "Is it possible to lose a football match 149–0… on purpose?". If the hook could describe an ordinary match or career, pick another story. Then tell it fast, with a twist every ~10 s, and keep the payoff for the end.
- **Hook rules (owner's request, 17 Dec, from the stats).** On TikTok viewers leave after 5–6 s on average (Hidilyn Diaz: 1.2 s) and finish under 3% of the videos; on Instagram 23–39% skip in the first 3 s. The first 3 seconds decide the reach, so:
  - **The surprising fact within the first 5 words / 1.5 s.** Start with the number, the object or the result, not with a warm-up: no « Is it possible to… », « This is the story of… », « Did you know… ». Weak: "Is it possible to win Olympic gold… after training with bamboo and bottles of water?" Strong: "Olympic gold… lifting bamboo and water bottles."
  - **One concrete contrast, at most 12 words**: a number, an age, a score, an object against the expected result. Best skip rates so far: Tuilagi "one family… three different countries" (22.8%), Roy Jones "86 punches to 32… and still lose" (24.4%). Worst: two ideas or an abstract word in the hook (ADHD 35.5%, Lance Armstrong 36.4%, Hidilyn 39%).
  - **Open a loop in line 2**: promise something kept for the end ("…and the ending is even crazier", "wait for what happened 35 years later"), and pay it off.
  - **Frame 1 moves**: the voice starts at 0.0 s, the title (6 words max, same words as the voice) is on screen from the first frame and the character is already in action; no fade-in, no empty background.
  - **Write 3 hook variants per video**, keep the strongest, and show the chosen hook first in the validation message.
  - Aim for 45–55 s in total: every second above that lowers the completion rate.
- **Right after the hook question**, a quick follow call-to-action: voice "Follow us for more crazy sports stories!" with a small FOLLOW card at the top of the screen, then straight into the story. `make_voice.py` adds it automatically at the end of line 0 (text in `pipeline/follow.py`) and `make_draw_frame` draws the card: do not write it in `script_data.py`, and keep the top of scene 1 (y ≈ 250–470) free of key info while it is on screen.
- No channel logo in the videos. End with the "Which story next?" end card, then the **thank-you page for the newest followers** (scene 7): in `script_data.py` add `from follow import thanks_line` and `LINES.append(thanks_line(7))` as the last line, and in `scenes.py` `def scene7(ctx, t): thanks_page(ctx, t, len(TL_LINES) - 1, BOUND[7])`. The names come from `followers.json` (see below). The old `follow_page` is no longer used at the end.
- Total length: aim for ≤ 60 s including the call-to-action (~2 s) and the thank-you (~5 s), so ~12 lines / ~140 words for the story itself.
- 4 videos per day (owner's request, 16 Dec: 4th slot at 14:03) = **4 different sports**, and not the same sports as the day before. Vary widely: archery, powerlifting, pétanque, equestrian, rowing, rugby, football, tennis, F1, athletics, boxing, swimming, cycling, basketball, weightlifting, and more (add a sport to `sportbanner.py` when needed).
- Topics: **crazy, improbable stories with twists** (rebondissements): absurd results, impossible comebacks, unbelievable cheats, bizarre accidents, unlikely heroes. Not only the Olympics: pro, amateur and non-professional sport are all welcome (local leagues, ultra races, village tournaments, weird records), as long as reliable sources tell the story. A story that is merely nice or sporting (e.g. a fair-play gesture) is not enough on its own: it needs a « no way! » moment. No politics, no polemics ("pas de vagues"). Check every fact with at least 2 reliable sources (web search) and keep only what they support; amateur stories need solid press coverage.
- If a video clearly performs better than the others, make one of the 4 a related or similar topic. If a comment asks for a specific athlete or story, make one of the 4 a reply video to it (show the comment as a card at the start, like `examples/f`, and thank the commenter at the end).

## 1. Setup
- `add_repo` romaindias-pixel/vulgarized-sport with push access, clone it to `/home/claude/vulgarized-sport`.
- `bash pipeline/setup.sh` (installs Python deps, downloads the Kokoro models, adds the duration output).

## 2. Newest followers (for the thank-you page)
- Instagram and TikTok do not give follower names through their APIs (Windsor only has counts), so `followers.json` at the repo root holds the 3 newest followers per platform, newest first, as given by the owner: `{"handle": "name", "say": "how the voice pronounces it"}` (check `say` with `k.tokenizer.phonemize`). An empty platform list is skipped; if both are empty, the line becomes a general thanks.
- If the Claude in Chrome tools are in the session, you may read the newest followers from the followers list of @vulgarized.sport on instagram.com and tiktok.com and update the file.
- In the validation message (step 6), show the names used and ask the owner for the newest ones (a screenshot of the followers list is enough). When they send new names: update `followers.json`, rebuild the videos not yet posted (`python3 make_voice.py`, `python3 ../../pipeline/mkaudio.py .`, `python3 make_audio.py`, `build.sh`), copy, push.

## 3. Choose the 4 topics
- Read `queue.json` (already done/planned topics: do not repeat them).
- Read `IDEAS.md`: the owner's ideas come first (at least one per day when one fits); move an idea to « Done » when you make it.
- Windsor.ai MCP: stats of the last 30 days on Instagram and TikTok (and YouTube if connected): views, likes, comments, shares, watch time; which sport/topic and which slot did best. Read recent comments for requests.
- For each candidate, write the hook question first and keep only the stories whose hook is truly « wow ». Entries with `"status": "rejected"` show what the owner did not like (e.g. `monti-1964`: too mild).
- Pick 4 topics/sports, assign one per slot. The audience is mostly French-speaking (TikTok viewers 78-95% France, Belgium, Switzerland on 16 Dec), so every slot targets Europe: put the strongest topic at `night` (21:03, prime time) or `evening`, a lighter one at `afternoon`.

## 4. Make each video (follow the examples closely)
- `bash pipeline/new_video.sh work/<slug>` then work **inside that folder**.
- Style references: `pipeline/examples/a` … `f` (script_data.py, scenes_x.py, sfx.py, thumb_x.py). Scene functions use `common.py` helpers (characters, flags, scoreboards, props, `end_card`, `follow_page`, `hook_title`).
- `script_data.py`: ~11–13 lines (~140 words), scenes 1–6 + scene 7 for the thank-you line (`thanks_line(7)`); `{display|spoken}` for numbers and hard names; check pronunciation with `k.tokenizer.phonemize`.
- `python3 make_voice.py` → `timeline.json`, `audio/voice.wav`.
- `scenes.py`: `SCENES = {1: scene1, …, 7: scene7}` and `draw_frame = make_draw_frame(SCENES)`. In scene1, call `hook_title(ctx, t, "LINE 1", "LINE 2?!")` last, so the first frame shows a big title in the feed.
- Check stills: `python3 preview.py <times…>` then `python3 ../../pipeline/sheet.py prev/sheet.png` and look at the sheet: nothing hidden by captions (y≈1240–1500), nothing cut, no overlaps, both feet drawn.
- `sfx.py` (cartoon effects synced with words, `DK_WIN`, `YDIP`), `python3 ../../pipeline/mkaudio.py .`, `python3 make_audio.py`.
- `bash ../../pipeline/build.sh . <slug>.mp4`, then check 3 stills taken from the final mp4.
- Thumbnail (`thumb.py`, like `examples/*/thumb_*.py`): sport banner at the top, a very big title readable in the feed, content kept in the 3:4 profile-grid zone (y 240–1680), date/place stamp at the bottom. Save as JPEG for the cover.

## 5. Publish for validation
- Copy to `videos/<slug>.mp4`, `covers/<slug>.jpg` (and `videos/<slug>-story.mp4` cut to ≤ 59.5 s if the video is longer than 60 s).
- Add the entries (usually 4) to `queue.json` with `"status": "pending"` for tomorrow's slots (fields like the existing entries: platforms `["instagram_reel", "instagram_story", "youtube", "tiktok_reminder"]`, captions with 5 hashtags for Instagram and 5 for TikTok, YouTube title/description/tags, and `instagram_comment`: the engagement comment the posting run puts under the reel, see POSTING.md §4c; @-tag the people it names only with handles verified as in POSTING.md §4e, and add what you checked to `handles.json`).
- Commit and push (`git -c push.negotiate=true push`).

## 6. Ask the owner (in French)
Send each video file and cover (SendUserFile) and, for each one: topic, slot, key facts with sources, captions, engagement comment. Say which followers are thanked at the end and ask for the newest ones (step 2). Ask: « Je valide les 4 ? » When the owner answers OK (all or some), set those entries to `"approved"` in `queue.json` and push. If they ask for changes, apply them, rebuild, push, and ask again. Entries left `pending` are not posted.

## 7. Posting-time check (owner's request, 16 Dec: post when videos do best)
- Every run, append to `stats/views.csv` one row per Instagram reel and TikTok video posted in the last 7 days (Windsor: Instagram `media_id, timestamp, media_views`; TikTok `video_id, video_create_datetime, video_views_count`; both timestamps are UTC): `snapshot_utc,platform,media_id,queue_id,slot,posted_paris,hours_since_post,views`. Match `queue_id` by the first 40 characters of the caption; `slot` from the Paris posting hour (8 morning, 14 afternoon, 18 evening, 21 night, other = manual). Commit it with the rest.
- Once a week (Monday), and as soon as each slot has at least 5 videos: for each video keep the row closest to 24 h after posting, take the median views per slot and platform, and tell the owner which slot does best and worst. If one slot is clearly weaker (at least 30% below the median of the others for 2 weeks), propose a new time for it; change the schedule (both scheduled tasks, `queue.json` slots, POSTING.md) only after the owner's OK. Topic matters more than time, so say how many videos the comparison rests on.

## Housekeeping
Keep the repo light: when a video has been posted on Instagram and YouTube for more than 3 days, you may delete its mp4 from `videos/` (keep covers and queue entries).
