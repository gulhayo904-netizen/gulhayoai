# Ustoz AI explainer reels (format approved by Gulhayo on 2026-12-14)

This is the ONLY reel format to publish from now on. Do NOT make the old cartoon skits
("Buva va sun'iy intellekt", kampir/buva/qaynona characters) any more.

## Look
1080x1920, 30 fps, 40-50 s, no background music (voice only).
Light grey textured background, mono header line on top (`// Ustoz AI — <series>` left, step counter right),
caption under it revealed word by word (key words in red serif italic), animated cards with a blue halftone
shadow in the middle, one full red scene in the middle of the video, Gulhayo's approved cartoon avatar
bottom-right changing pose on every scene. No third-party logos, no copied scripts, no unverified statistics.

## Files
- `toolkit/explainer2.py <ru|uz> words.json out.mp4 [stills]` renders the video WITHOUT the avatar and writes
  `out_sched.json` in stills mode. Texts (dict `T`), the 13 scene functions `sc0..sc12`, `POSES` and `HDR` are
  written for the topic "What is Claude Code": for a new topic copy the file, rewrite `T`, the scenes and the
  key words, keep exactly 13 sentences in the voice-over (one scene per sentence) or change the count everywhere.
  It needs `/home/claude/work/engine.py` (copy `toolkit/engine.py` there) and the DejaVu fonts.
- `toolkit/comp.py` runs inside an ElevenLabs sandbox node: keys the avatar pose sheet, puts the pose of each
  scene on the video and muxes the voice. Env: CLIP, VOICE, SHEET, OUTF, SCHED
  (`{"total":s,"scenes":[[t,pose],...],"talk":[[a,b],...]}`).

## Pipeline (ElevenLabs connector + GitHub + Windsor)
1. Check `account_get_usage`. One voice-over costs about 400 credits. If fewer than 600 credits remain, publish
   nothing, and say so in the run summary. Never generate images or video (no budget).
2. Write an original 13-sentence script (about 95 words). Voice: Uzbek `dQR1p9Ft6NUixxE7xn1l` (Dilzoda),
   Russian `TeHM1srC510U976rvUis` (Zlata Belova), model `eleven_v4`, generations_count 1, on flow
   `kANMFYcE45Pto3ppm6oW`. Spell product names the way they sound ("Klod Kod") and map them back in captions.
3. Read word timings from `creative_get_flow_run_status` (`words`), save as words.json
   (`[{"text","start","end"}]`, tags in [brackets] are skipped by the renderer).
4. Render stills, LOOK at them (no clipped text, captions do not overlap cards), then render the base video.
5. Push the base video to branch `reels` (`reels/<date>_<slug>_base.mp4`), attach its raw URL to the flow with
   `creative_attach_reference_file`.
6. Add a sandbox node (`eleven_sandbox`, timeout_seconds 180, assets clip=video, voice=audio, sheet=image,
   output reel.mp4 video) with connect_from [base video node, voice node, `pLww4IQsQSHbiwpvPEMV`] (the approved
   avatar sheet, generation `Gwc6vp4r471nuoBVkDRn`; poses: 0 talking, 1 finger up, 2 shrug, 3 arms up,
   4 open palm to the side, 5 waving). Script = heredoc of `comp.py` + `export SCHED=...` +
   `export OUTF="$OUT/reel.mp4"` + `python3 /tmp/comp.py`. Run it (costs 0), wait about 2.5 minutes, take
   `content_url` from `creative_get_flow_run_status`.
7. Publish at once with Windsor (`instagram`, account `17841464604485174`): `create_video_post`
   (share_to_feed true, is_ai_generated true), the same again with `trial_params {"graduation_strategy":"MANUAL"}`,
   and `create_story`. Caption in her format: hook line with emoji, 2-3 lines, three ✨ points, a 🤍 line,
   save/subscribe call ending with ⤵, hashtags.
8. Append one line to `toolkit/series_log.md` (date, language, topic, media ids) and push.

## Topics (series "Claude Code 0 dan" / "Claude Code с нуля", then AI in plain language)
1 What is Claude Code (done 2026-12-14) · 2 How to install it · 3 How to talk to it (good task wording) ·
4 What you can build first · 5 Typical beginner mistakes · 6 Claude Code vs chat for a small business ·
then continue with practical AI topics for Uzbek entrepreneurs and creators. One topic per day:
morning run = Uzbek (Latin) version, evening run = Russian version of the same topic.
