# VU Lecture Studio — instructions for Claude

**Owner:** Muhammad Yasir Ali (VU student, non-technical). He opens a new chat (any Claude account),
gives only this repo's link and says what he wants. You must already know everything from these files.

- Reply in **Roman Urdu**, simple, step by step, with finished results (not plans).
- He does not do technical work. You write the scripts, render, and hand him links + YouTube text.
- Read these files at the start of every chat: `docs/RULES.md` (owner rules — always follow),
  `docs/SCRIPT_GUIDE.md` (lecture JSON format), `docs/LESSONS.md` (mistakes not to repeat).

## What this repo does
VU subject handout (PDF) → **one short Urdu explainer video per lecture** (slides + male Urdu voice)
→ GitHub Release with the MP4 + thumbnail → YouTube title/description/tags text.

## Start of a chat
1. Read the 3 docs above and every `subjects/*/subject.json` (progress per subject).
2. Ask in Roman Urdu, only if not already clear from his message:
   - new subject? → he uploads the handout PDF (put it at `subjects/<CODE>/handout.pdf`)
   - next lecture(s) of a subject? which numbers?
   - midterm / final preparation video?

## Making a lecture video (do all of it)
1. **New subject:** save handout as `subjects/<CODE>/handout.pdf`, run
   `python tools/split_handout.py subjects/<CODE>/handout.pdf`, check `text/index.json`, then create
   `subjects/<CODE>/subject.json` (copy the CS506 one).
2. Read `subjects/<CODE>/text/LNN.txt` **completely**. List the important topics, definitions, code,
   differences and exam points.
3. Write `subjects/<CODE>/lectures/LNN.json` (format: `docs/SCRIPT_GUIDE.md`, rules: `docs/RULES.md`).
4. `python tools/check_lecture.py subjects/<CODE>/lectures/LNN.json` → fix every ERROR.
5. `python -m studio.render <json> --frames-only` → open 3-5 PNGs from `.work/<NAME>/img/` with the Read
   tool and check nothing is cut off, overlapping or too small. Fix and repeat.
6. Commit + push to `main`. The **Render lecture video** GitHub Action makes the real voice
   (this sandbox cannot reach the Microsoft voice service; `PREVIEW=1` gives a silent local test only),
   renders the MP4 and publishes Release `<CODE>-LNN`.
7. Watch it: `gh run list -w "Render lecture video" -L 3`, `gh run view <id> --log-failed` if it fails.
8. Give the owner:
   - the MP4 download link: `https://github.com/yasir-ali369/vu-lecture-studio/releases/download/<NAME>/<NAME>.mp4`
   - the thumbnail link (same place, `<NAME>-thumbnail.jpg`)
   - from `subjects/<CODE>/out/<NAME>-youtube.md`: the 3 titles, the description and the tags,
     **each in its own code box** so he can copy them.
9. Update `subject.json` (status of that lecture) and add any new learning to `docs/LESSONS.md`. Commit.

Several lectures in one push are fine (the Action renders each changed JSON).

## Prep videos
- Midterm prep: `"lecture": "MID"` → name `<CODE>-MID`. Covers the midterm lectures (ask the owner for the
  range if unsure). Final prep: `"lecture": "FINAL"`, whole course with more weight on post-midterm lectures.
- Same JSON format; mostly `points`, `definition`, `compare`, short `code`, and **many MCQs**.

## Files
- `studio/slides.py` — slide designs (title, points, flow, definition, code, compare, mcq, summary, outro, thumbnail)
- `studio/voice.py` — edge-tts voice `ur-PK-AsadNeural` (male), cache, silent preview mode
- `studio/render.py` — JSON → beats → voice → slides → MP4 + thumbnail + YouTube text (+ auto chapters)
- `tools/split_handout.py`, `tools/check_lecture.py`, `tools/voice_samples.py`
- `.github/workflows/render.yml` (render on push), `voice-test.yml` (voice samples for the owner)
- `config.json` — channel name, voice, speed
