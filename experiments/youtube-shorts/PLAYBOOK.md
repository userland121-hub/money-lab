# Shorts playbook (for the scheduled video chats)

The owner is not technical. They upload the finished video themselves; you make it, check it, save it and send it.

## Schedule: one video per run
- **Monday run → FUN FACTS channel** (Claude uploads these for the owner via Claude in Chrome on their computer).
  Mind-blowing facts ("X facts that sound fake"), surprising true stories, "what would happen if" explainers.
  Money facts/stories are welcome when they are genuinely fun. Max (the cartoon host) presents; male voice.
  Like `facts_animated.py --host`: a drawn animation for every fact.
- **Thursday run → FPV drone channel** (the owner uploads these manually). A beginner tip, explainer or "X things"
  list (gear, flying skills, safety, rules, simulators, batteries, maintenance). Max presents.
- In `UPLOAD.md`, start each new section's heading with the channel: `[FUN FACTS]` or `[FPV]`.
- Check `TOPICS.md` first and never repeat a topic.

## Accuracy rules (never break these)
- Every fact must be confirmed by at least 2 independent sources, or computed in the script (then check it a second
  way, e.g. a closed-form formula). Drop any detail only one source gives.
- Name sources in the on-screen footer and the description. Laws/rules: add "check <official site>".
- Never fake real people: no invented quotes, no made-up scenes of real people, no "AI person giving advice".
- Money: say "not financial advice" and that returns aren't guaranteed when projecting growth.
- No copyrighted footage, logos, music or characters. All visuals are drawn in code; music is generated in code.

## Style (copy what already works)
- 25–45 s, vertical 1080x1920. Hook in the first 2 seconds, no intro. End on a line that loops back to the hook.
- Use `motion.py` (moving background, pop-in text, word-by-word captions, progress bar, whooshes).
- Voices: Max / FPV videos `am_michael` (male); money videos without Max `af_heart`. Set `ms.VOICE` in the script.
- Max presents with `gestures=[...]` (wave first and last scene, point in between). Use him on FPV videos and,
  when it suits, money videos.
- Examples to model on: `fpv.py` (drawn drones/radio + Max), `facts_animated.py` (drawn per-fact animations),
  `news_fed_dec2026.py` (news, sourced), `story_and_facts.py` (story).

## Steps
1. `bash setup_voice.sh` (from `experiments/youtube-shorts/`; installs the voice + downloads the model, ~2 min).
2. Research (WebSearch works; Perplexity/Firecrawl may be blocked). Write the facts + sources down first.
3. Next number = highest number in `videos/` + 1. Write `NN_<slug>.py` (import `motion as mo`, `make_shorts as ms`).
4. Render: `KOKORO_DIR=model .venv/bin/python NN_<slug>.py` → `out/NN-<slug>.mp4`.
5. **Look at it**: pull 8–10 frames with ffmpeg into a contact sheet and Read it. Fix overlaps, text off-screen,
   wrong numbers. Check loudness is about -14 to -16 LUFS (`ffmpeg -i f.mp4 -af ebur128 -f null -`).
6. Copy the mp4 into `videos/`, add a section to `UPLOAD.md` (title ≤ 60 chars with #shorts, description with the
   facts, sources and hashtags), add a line to `TOPICS.md`.
7. Commit on your branch, then merge into `main` and push `main` (only files under `experiments/youtube-shorts/`
   may change; never commit `.venv/`, `model/` or `out/`). The owner has approved this for these runs.
8. Send the mp4 with SendUserFile (status proactive) and finish with a short plain-English message: what the video
   is about, which channel, the title, and "ready to upload; text is in UPLOAD.md".
