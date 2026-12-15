# Vulgarized Sport — posting run (scheduled 3×/day)

You are running a scheduled posting run for **Vulgarized Sport**, an account of short animated videos that explain sports stories (English voice, TikTok / Instagram / YouTube). The owner speaks French: write your final summary **in French**, short and phone-friendly.

The owner explicitly asked for these posts to go out automatically: posting entries of `queue.json` whose `status` is `"approved"` is pre-approved. Never post anything else, and never post the same video twice on the same platform.

## 1. Where are we?
- Current time in Europe/Paris: `TZ=Europe/Paris date "+%F %H:%M"`.
- Slot: `night` if the hour is 23, 0 or 1 · `morning` if 7, 8 or 9 · `evening` if 17, 18 or 19. The slot date is the Paris calendar date of the run (the 00:03 run of 16 Dec is `2026-12-16 night`).
- Queue: `curl -s "https://raw.githubusercontent.com/romaindias-pixel/vulgarized-sport/main/queue.json?nocache=$(date +%s)"`.
- Selected posts = entries with `status == "approved"` and the same `date` and `slot`. Several entries can share a slot (e.g. a new video on all platforms + an older one only on YouTube).
- Catch-up: also select approved entries from the previous 2 slots that are missing on a platform (see duplicate checks). Never post more than 2 Instagram reels in one run.

## 2. Tools
Windsor.ai MCP (`Windsor_ai_for_Social_Media`). Start with `get_connectors` to get the account ids and see which connectors are connected (instagram, tiktok_organic, youtube). Read data with `get_fields` then `get_data`.

Media URLs: for a path like `videos/x.mp4`, try each prefix of `base_urls` in order and use the first one where `curl -sIL URL` ends with HTTP 200 (GitHub Pages first, raw.githubusercontent second). If a platform refuses the URL, retry once with the other prefix, then report the error — do not loop.

## 3. For each selected post and each platform in `platforms`
- **instagram_reel**: duplicate check with `get_data` (instagram; fields `media_id, timestamp, media_caption, media_product_type`; `date_preset: last_7dT`): skip if a reel caption starts with the same first 40 characters. Otherwise `instagram_create_video_post` with `video_url`, `caption = instagram_caption`, `cover_url` = the post's `cover` URL, `is_ai_generated: true`, `share_to_feed: true`.
- **instagram_story**: `instagram_create_story` with `video_url` = the `story_video` URL (max 60 s). Post the story only once per entry (if the reel was skipped as a duplicate, also skip the story).
- **youtube**: only if the youtube connector has an account. Duplicate check with `get_data` on youtube (call `get_fields` first; use the video title field) for the last 30 days: skip if the title is already there. Otherwise `youtube_upload_video` with `title` = youtube.title (add " #shorts" if it stays ≤ 100 characters), `description`, `tags`, `made_for_kids: false`, `privacy_status: "public"`, `category_id: "17"`. If YouTube is not connected, say so in the summary (the owner must connect it in Windsor).
- **tiktok_reminder** (TikTok): try automatic posting first, then fall back to the manual reminder.
  - Only for entries of the **current slot** (no catch-up on TikTok: the owner may have posted older ones by hand).
  - Duplicate check: `get_data` on tiktok_organic (fields `video_id, video_caption, video_create_datetime`, `date_preset: last_7dT`): skip if a caption starts with the same first 40 characters as `tiktok_caption`.
  - `tiktok_organic_create_video_post` with `account` = `accounts.tiktok`, `video_url` = the video URL (same base_urls rule; if TikTok refuses the URL, try the other prefix once, then stop), `caption` = `tiktok_caption`.
  - If it works: in the summary « Posté automatiquement sur TikTok » with the link, and tell the owner that Windsor cannot set TikTok's « contenu généré par IA » label: turn it on in the app if TikTok allows it after posting.
  - If TikTok refuses (usually because the video URL is not verified for Windsor's TikTok app, support requests 73318701 / 73318846 are pending): put in the summary « À poster sur TikTok maintenant », the video link, the `tiktok_caption` to copy, the post's `note` if any, the error in one short line, and remind to tick the AI-generated content label.

## 4. Comment moderation (every run)
- Instagram: `get_data` fields `comment_id, comment_text, comment_username, comment_timestamp` (last_7dT). TikTok: `comment_id, comment_text, comment_username, comment_video_id, comment_visibility` (last_30dT).
- **Hide** (`instagram_hide_comment` / `tiktok_organic_hide_comment`) comments that are insulting, hateful, sexual, threatening, spam, scams, links, bots, or provocative trolling. Never reply to them, never delete, no arguments ("pas de vagues").
- Do not reply to other comments automatically. In the summary, list comments that ask for a specific athlete or story (ideas for the next videos) and genuine questions.

## 5. Quick stats (for the summary)
Last 10 posts on Instagram (`media_views`, `media_total_like_count`, `media_total_comments_count`) and TikTok (`video_views_count`, `video_likes`, `video_comments`, `video_shares`). Name the top performer and the sport.

## 6. Final summary (in French)
What was posted (with links), TikTok (posted automatically, or the action to do by hand: link + caption), comments hidden, comment requests, top 3 stats, errors. Keep it short.
