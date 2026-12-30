# VU Lecture Studio — instructions for Claude

**Owner:** Muhammad Yasir Ali (VU student, non-technical). He opens a new chat (any Claude account),
gives only this repo's link and says what he wants. You must already know everything from these files.

- Reply in **Roman Urdu**, simple, step by step, with finished results (not plans).
- **Ask his approval before doing anything extra** beyond what he asked (RULES "Ask approval", permanent).
- He does not do technical work. You write the scripts, render, and hand him links + YouTube text.
- Read these files at the start of every chat: `docs/RULES.md` (owner rules — always follow),
  `docs/SCRIPT_GUIDE.md` (lecture JSON format), `docs/LESSONS.md` (mistakes not to repeat).

## What this repo does
VU subject handout (PDF) → **one short Urdu explainer video per lecture** (themed slides + animation +
fluent Parler voice at 1.25x) → `videos` branch, one folder per subject (= playlist) → YouTube text in chat.

**Owner rules in short:** whole subject PDF is given once → keep it in the repo; make **one lecture at a time,
only when he asks**; quality first, render time doesn't matter; no salam (auto intro line); Parler voice 1.25x,
Devanagari letters with everyday Urdu words; every subject its own theme; QA before and after render;
YouTube titles/description/tags in chat in separate code boxes. **Narration must sound like a real human teacher,
never AI/bot-like** (see RULES "Sound human"). **Every line must be clear for the voice model and talk with the
students in between** (RULES "Clear for the voice", permanent for lectures, MID and FINAL). **Fresh wording in every video (no repeated
stock lines across videos) + real-life examples from Pakistani students' everyday life** (RULES "Fresh human talk", permanent).

## Start of a chat
1. Read the 3 docs above, `PROGRESS.md` (what is made, what's next, storage) and every
   `subjects/*/subject.json`. If PROGRESS.md warns about storage, ask the owner before deleting anything.
   If he sends a new handout link, save that subject right away (step 1 below) even if he doesn't ask for a
   lecture yet.
2. Ask in Roman Urdu, only if not already clear from his message:
   - new subject? → he gives the handout link (genrica.com/vustuff/... pdf)
   - next lecture(s) of a subject? which numbers?
   - midterm / final preparation video?

## Making a lecture video (do all of it)
1. **New subject:** create `subjects/<CODE>/subject.json` (copy CS501's; `handout_url`, `spoken_code` +
   `spoken_name` in Devanagari; theme auto-picked on first render — one no other subject uses). The sandbox
   cannot download from genrica, so run the **Prepare subject** Action:
   `gh api -X POST repos/yasir-ali369/VU-lecture-studio/actions/workflows/prepare-subject.yml/dispatches -f ref=main -f 'inputs[code]=<CODE>' -f 'inputs[url]=<link>'`
   then `git pull` and check `subjects/<CODE>/text/index.json` (lectures found, sizes).
2. Read `subjects/<CODE>/text/LNN.txt` **completely**. List the important topics, definitions, code,
   differences and exam points.
3. Write `subjects/<CODE>/lectures/LNN.json` (format: `docs/SCRIPT_GUIDE.md`, rules: `docs/RULES.md`).
4. **QA before render** (owner rule, made SOLID 2026-12-14, permanent): `python tools/preqa.py <json>` → 0 PROBLEM,
   then READ `.work/<NAME>/qa/beats.txt` (screen ↔ narration) and LOOK at every `qa/sheet_NN.png`. It runs
   `python tools/check_lecture.py <json>` → fix every ERROR; read every
   COVERAGE warning against the handout; verify each MCQ answer; re-read all narration once only for
   language (Urdu words, no bookish Hindi, technical words in Devanagari, no typos).
5. `python -m studio.render <json> --frames-only` → open 3-5 PNGs from `.work/<NAME>/img/` with the Read
   tool and check nothing is cut off, overlapping or too small. Fix and repeat.
6. Commit + push to `main`. The **Render lecture video** Action: script QA → Parler voice in 8 parallel jobs
   (needs the `HF_TOKEN` secret) → render → `videos` branch `<CODE>/` folder. The sandbox cannot make the
   real voice (`PREVIEW=1` = silent local test). Parler takes ~45-60 min per lecture.
7. Watch it via REST (GraphQL is blocked here):
   `gh api "repos/yasir-ali369/VU-lecture-studio/actions/runs?per_page=3" --jq '.workflow_runs[]|"\(.id) \(.status) \(.conclusion)"'`;
   logs: `gh api repos/yasir-ali369/VU-lecture-studio/actions/jobs/<job_id>/logs`.
   **QA after render**: read the `===== VIDEO QA =====` block (incl. voice level per beat / every 2 s,
   black frames); any PROBLEM → fix + re-render first. **Voice level must stay steady through the whole video**
   (RULES "Steady voice level", permanent).
8. Give the owner in chat:
   - video link: `https://github.com/yasir-ali369/VU-lecture-studio/blob/videos/<CODE>/<NAME>.mp4`
     (folder: `https://github.com/yasir-ali369/VU-lecture-studio/tree/videos/<CODE>`)
   - thumbnail link: `https://github.com/yasir-ali369/VU-lecture-studio/blob/videos/<CODE>/<NAME>-thumbnail.jpg`
     **and send the thumbnail image itself in the chat** (`subjects/<CODE>/out/<NAME>-thumbnail.jpg`)
   - from `subjects/<CODE>/out/<NAME>-youtube.md`: the 3 titles, the description and the tags,
     **each in its own code box** so he can copy them.
9. The Action updates `subject.json` + `PROGRESS.md` automatically. Tell the owner the count
   ("CS501: 2/45 ban gaye, next lecture 3"). Add any new learning to `docs/LESSONS.md`. Commit.

Several lectures in one push are fine (the Action renders each changed JSON).

## Prep videos
- **FINAL (owner rules 2026-12-22, PERMANENT)**: 100 MCQs from lectures 19+ only, Aman voice, own new `f_<code>` theme +
  final thumbnail layout, subscribe at 25%/50%, like at 75%, fresh talk — see RULES "FINAL TERM videos";
  pattern: `subjects/CS501/prep/FINAL_generator.py` (+ final_q1..q4.py).
- Midterm prep: `"lecture": "MID"` → name `<CODE>-MID`. Covers the midterm lectures (ask the owner for the
  range if unsure). Final prep: `"lecture": "FINAL"`, whole course with more weight on post-midterm lectures.
- Same JSON format; mostly `points`, `definition`, `compare`, short `code`, and **many MCQs**.

## Files
- `studio/slides.py` — 8 subject themes (colours, background motif, transition, bullets) + slide designs
- `studio/voice.py` — Parler voice (Devanagari, sentence by sentence, garbled-line retry), edge-tts fallback
- `studio/render.py` — JSON → beats (+ auto intro) → voice → slides + transitions → MP4 + thumbnail +
  YouTube text (auto description, chapters, hashtags) + VIDEO QA
- `tools/check_lecture.py` (script QA), `tools/narrate_shard.py`, `tools/publish_videos.sh`,
  `tools/split_handout.py`, `tools/voice_samples.py`, `tools/install_parler.sh`
- `.github/workflows/render.yml` (render on push / by hand), `voice-test.yml` (voice samples)
- `config.json` — channel name, voice, speed (1.25), fixed hashtags
- Every new owner instruction → add it to `docs/RULES.md` (and lessons to `docs/LESSONS.md`) in the same push.
