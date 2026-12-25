# Shorts playbook (for the scheduled video chats)

The owner is not technical. They upload the finished video themselves; you make it, check it, save it and send it.

## Schedule: one FUN FACTS video every day
Read `CHANNEL_NOTES.md` first: channel name, playlists, what is already scheduled and upload-form quirks.
In each new UPLOAD.md section add a **Playlist:** line (Animal / Space / Math Facts That Sound Fake).
Early data: the math-style "sounds fake" Short (#08) beats space (#11); mix math in with animals.
- Channel: FUN FACTS only (the FPV channel is retired; the owner may post FPV videos themselves).
  Claude uploads these for the owner via Claude in Chrome on their computer.
- Mind-blowing facts ("4 ___ facts that sound fake": space, body, animals, history, numbers, money),
  surprising true stories, "what would happen if" explainers. Vary the subject day to day.
- Max (the cartoon host) presents; male voice `am_michael`. A drawn animation for every fact.
  Best model: `11_space_facts.py`.
- In `UPLOAD.md`, start each new section's heading with `[FUN FACTS]`.
- Check `TOPICS.md` first and never repeat a topic.

## CURRENT FORMAT (owner's brief, 24 Dec 2026): use this for every new video
- Data at 24 Dec: math 54% stayed (best), space 42%, wombats 21%, lyrebird 26%, beetle 27%. The
  "4 ___ FACTS THAT SOUND FAKE" card beat opening straight on an animal; the single-animal lyrebird lost viewers at 4-7 s.
- Build with `ff.py` (see `15_math_a.py`): Max on screen from frame 1; hook card "4 [TOPIC] FACTS / THAT SOUND /
  FAKE (red)" + "#4 is the craziest", no fact revealed; fact 1 starts at 3 s; facts 1-3 ~6-7 s each (claim, big
  number/visual, one line of proof); fact 4 = strongest, 8-10 s, end on the payoff, no outro. 25-36 s total.
- Something on screen changes every 1-2 s. Short spoken sentences.
- Mostly math/number facts. Title style: "4 ___ facts that sound fake (but it's just math) #shorts".
  Description lists the facts with sources/assumptions and ends with a question.
- Never reuse a fact from TOPICS.md (incl. 42 folds, million vs billion seconds, birthday 23, 52-card deck).
- Animal test (#18): if it keeps 40%+, keep some animal videos; if ~25%, drop animals.
- Format test (#19): "Would you survive...? (second by second)" ticking clock, real science only (no fiction).
  Big what-if Shorts (e.g. a ~30M-view "What if humans had..." Short) open with "If..."/"When..."; #19 opens
  "If you got thrown into space without a suit...". Compare its stayed-to-watch with the 4-facts videos.
- Story mode (#20, owner asked for better animation and longer videos): `mo.render(..., story=True)` lets each scene
  draw Max itself (`max_sprite`/`put_max` in `20_space_story.py`, lip-synced via `mo.MOUTH`), with full backgrounds,
  so Max acts in the story (floating, tumbling, swelling, rescued). ~60-75 s. Compare its stayed-to-watch and
  average % viewed with the short versions before switching.

## What the numbers taught us (update as data comes in)
- #08 "4 facts that sound fake" (first upload, ~11 h): 649 views, 95% from the Shorts feed, **49.5% stayed to watch**,
  9 likes. The title-card opening lost half the viewers in the first second or two.
- So, for every video:
  - **No title card.** Frame 1 shows the single most shocking visual and the voice states the most shocking fact
    immediately (e.g. the Sun filling with Earths + "1.3 million Earths fit inside the Sun").
  - Then 2–3 more facts, fast. **Target 22–30 seconds.**
  - Pick topics that are visual and surprising (animals, human body, "what would happen if", space, weird history).
  - Goal: "stayed to watch" above 60%.
- #11 space facts, uploaded in the OLD layout (title card first, 38 s), ~2 h: 283 views, **37.8% stayed**, +1 sub.
  Worse than #08: confirms the title-card opening and longer length cost viewers.
- From #12 on, the hook scene is full screen with no Max (gesture `None`), so the shocking picture is big in frame 1.
- What big facts channels do (research 2026-12-22): the hook lands in the first ~2 seconds; on-screen text
  matters because many people scroll on mute; short punchy hooks; a curiosity gap ("and that's not even the
  weirdest one"). Copy formats, never other channels' videos, art or wording.
- Test plan (from the owner's growth plan, 22 Dec): alternate single-animal Shorts and 4-fact lists for 10 videos,
  animals only. Log stayed-to-watch, average % viewed, likes per 1,000 views and shares at day 7, then compare medians.
- Don't overstate facts to make a hook: say "sometimes" when a behaviour is uncommon, and say when the famous
  example was a zoo animal (e.g. the chainsaw lyrebirds).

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
