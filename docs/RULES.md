# Owner rules (always follow) — every new owner instruction is added here

Channel name: **VU HUB** (logo + banner: `branding/`, made by `tools/branding.py`; original design, never the
university's own logo).

## Videos
- **One video per lecture**, lecture by lecture. Every subject = one folder on the `videos` branch
  (= one YouTube playlist): `videos/<CODE>/<CODE>-LNN.mp4` + thumbnail + YouTube text.
- The owner gives the subject's handout file. Explain it **lecture by lecture**: cover the lecture
  **completely** with all important points; less important points may be added but very briefly.
  Nothing unnecessary. Usually 8–20 min, never more than 30 min.
- Explain like a friendly senior: main concept → simple real-life example → exam tip.
- Most subjects are **coding subjects**: show the code and explain it line by line (`code` slide with steps),
  show the output. Code must compile (QA checks it). Keep each block ≤ 22 lines.
- Every lecture ends with 3–5 MCQs, Quick Revision (`summary`) and the outro with the next lecture's topic.
- Also a **midterm preparation** and a **final term preparation** video per subject.
- **Every subject has its own look**: own colours, background pattern, transition animation and bullet style
  (theme in `subject.json`, auto-picked from unused themes in `studio/slides.py`). Never reuse a theme
  that another subject already has (8 themes; add a new one when they run out).


## Fresh human talk in EVERY video + local real-life examples (owner rule 2026-12-15 — PERMANENT, lectures, MID, FINAL)
"Midterm mein bhi human ki tarah baat kiya karo, har video mein same dialog na bolo, badal badal ke bolo; koi baat
karni ho to students ko real life example do unke culture ka taa ke zyada samjhein."
- Never reuse the same stock lines from video to video (question intros, answer lines, section openers, outro).
  Every MID/FINAL generator gets its OWN intro/reveal/section/outro wording, written fresh for that subject.
  `tools/check_lecture.py` warns when a narration sentence already appears in another subject's video.
- Explain hard ideas with everyday Pakistani student life: chai dhaba, cricket, rickshaw/bus route, load-shedding,
  Easypaisa/JazzCash, bazaar bargaining, Eid shopping, mobile load, VU LMS/quiz deadlines, hostel, ammi's grocery
  list, etc. Short, natural, respectful, never forced — about one example per section/topic, more where it helps.
- Talk WITH the students in between (as already required): ask, encourage, warn about common mistakes.

## Prep videos are not a "topic" (owner rule 2026-12-15 — PERMANENT)
"Mid term ki video mein bhi ye kehte ho ke aaj ka topic kaafi important hai — ye topic thori hai, preparation hai."
MID/FINAL videos never call themselves a "topic" / "aaj ka topic". The automatic opening line uses its own prep
greetings (`GREET_PREP` + `PREP_LINE` in studio/render.py, varied per video); lectures use `GREET_LECTURE`.
Same in every hand-written line of a prep video: say "tayyari", "revision", "sawal", not "aaj ka topic".

## Ask approval before anything EXTRA (owner rule 2026-12-15 — PERMANENT)
"Extra kuch karne se pehle pooch liya karo, approval." Do exactly what the owner asked. Anything beyond the words
of his request — deleting more than he named (e.g. a MID video/thumbnail when he said "lectures"), re-making,
changing other subjects, renaming, restructuring — first ask him in chat and wait for his yes. When a request
could be read two ways (e.g. "sare lecture delete" = weeks only, or weeks + MID?), ask; never pick the wider one.

## Working pace (owner rule 2026-12-08)
- The owner gives the subject's **handout link** (e.g. genrica.com/vustuff/...pdf). Don't store the PDF:
  save the link in `subject.json` (`handout_url`) and run the **Prepare subject** Action (code + link), which
  downloads it on GitHub, splits it into `subjects/<CODE>/text/LNN.txt` and commits the text.
  Subjects have ~45 lectures. Cover **only the topics that are in the handout** for that lecture.
- Make videos **lecture by lecture, only when the owner asks** ("lecture 5 banao" / "next lecture").
  Never start the next lecture on your own. Each chat: do the lecture he asked for, deliver, stop.
- **Quality is the only priority — render time is never an issue.** Explain every lecture the right way for
  students: correct, complete, easy.

## Subjects, record and storage (owner rule 2026-12-08)
- The owner sends handout links for more subjects over time: **save every link right away** (new
  `subjects/<CODE>/subject.json` + run Prepare subject), even if no lecture is made yet. He can ask for any
  subject's lecture at any time.
- Keep the record: `PROGRESS.md` (auto-updated after every render) shows per subject how many lectures are
  made and which one is next. The owner will not remember — tell him from PROGRESS.md when he asks.
- Storage: when space gets full (PROGRESS.md warns above 4 GB), **ask the owner before deleting** any video.
  Never delete on your own.

## Opening (owner rule 2026-12-08)
- No salam. Every video starts with: "Hi students! Aaj hum <CODE> <subject name> ka lecture number N
  dekhenge" — this line is added automatically from `subject.json` (`spoken_code`, `spoken_name`).
  The title slide's own `say` then says in 1–2 sentences what we will learn today.

## Voice and language
- Voice: **Parler** (same fluent voice as Infinite Uplift), warm and confident teacher tone,
  **speed 1.25x by default** (`config.json`). Fallback only if Parler breaks: Asad (`"voice": "asad"`).
- Narration is written in **Devanagari letters** (Parler reads Devanagari best), but the words are
  **modern everyday Urdu + English** — how Pakistani students talk. Never Sanskrit/bookish Hindi
  (`तथा, अतः, प्रश्न, उत्तर, महत्वपूर्ण, आवश्यक, सरल, द्वारा, परीक्षा...` → `और, इसलिए, सवाल, जवाब,
  इम्पॉर्टेंट, ज़रूरी, आसान, से, एग्ज़ाम`). QA (`tools/check_lecture.py`) blocks these.
- English/technical words are written in Devanagari so they are pronounced right:
  जेवीएम, कम्पाइलर, क्लास, ऑब्जेक्ट, मेथड, वेरिएबल, लूप, डेटाबेस, सर्वर, रिक्वेस्ट, एरर.
  No English letters in narration. Code is read in words: `System.out.println` → सिस्टम डॉट आउट डॉट प्रिंटलाइन.
- Use **English words generously** — common modern friendly language, the way students mix Urdu and
  English (टॉपिक, डिफ़रेंस, सिंपल, इम्पॉर्टेंट, एग्ज़ाम, कॉन्सेप्ट). Urdu only for everyday glue words
  (यानी, मतलब, असल में, फ़र्क़, ज़रूरी, आसान). Never traditional/bookish Hindi or Urdu.
- Short, clear sentences; easy wording; warm, confident tone. Never read the handout word by word.

## Clear for the voice + talk with the students (owner rule 2026-12-14 — PERMANENT, every lecture, MID and FINAL)
The owner heard weak / mispronounced words, especially at the start. Write every narration line so Parler can read
it fluently, and so it sounds like a teacher sitting with students, not a bot:
- **Open every beat with an easy, common word** (तो, अब, देखिए, ये, यहाँ, सबसे पहले, अच्छा ...) — never start a beat
  with a spelled-out code (सी पी यू, बी आर एल ...), a number, or a heavy/rare word. Say "ये बी आर एल ..." not "बी आर एल ...".
- **Short, clear sentences**: one idea each, ~8-22 words, commas where you would breathe. No sentence over ~30 words.
- **Plain text only** in narration: numbers in words, acronyms letter by letter with spaces, NO brackets, quotes,
  slashes, dashes, ellipses, symbols. (voice.speakable() also strips them, but write it clean in the first place.)
- Avoid tongue-twisters: don't pile 3-4 English terms in one breath; put a small easy word between them.
- **Talk with the students in between** (lectures too, not only MID): a question to them ("सोचिए, अगर ... तो क्या
  होगा?"), a reassurance ("ये पहली बार में सबको मुश्किल लगता है"), an exam tip ("पेपर में ये ऐसे आता है"), a small
  personal teacher remark. 3-5 per lecture, natural, never the same line twice in a video.
- QA: `tools/check_lecture.py` warns on beats that open with a spelled code, digits/symbols in narration and very long
  sentences — fix every such warning before pushing.
- Voice engine (studio/voice.py, 2026-12-14): softer trim (150 ms pre-roll, no more chopped first sounds), every
  sentence take is checked for a weak/swallowed opening and re-generated (best of up to 5 takes), loudness smoothing
  so a soft first word is not lost; the auto intro starts with a full greeting sentence (not a lone "हाय स्टूडेंट्स!").

## Sound human, never like AI / a bot (owner rule 2026-12-09 — applies to EVERY video: lectures and prep)
Write narration the way a smart, friendly senior/teacher really talks to students, not like a template:
- **No fixed formulas repeated** in every video or every slide ("चलें शुरू करते हैं", "तो ये था आज का टॉपिक",
  "अब देखते हैं", "सही जवाब है ..., यानी ..."). Vary openings, transitions and endings; each video sounds fresh.
- **No talking about the video itself** ("ये वीडियो ऐसे चलेगी", "इस स्लाइड में", "ऊपर टैग पर लिखा है") — just teach.
- Talk like a person: small natural reactions and asides ("ये वाला सवाल बहुत लोग ग़लत करते हैं", "मुझे पता है ये
  टर्म्स थोड़ी मिलती जुलती लगती हैं", "सोचिए आप किसी बैंक में काम कर रहे हैं..."), rhetorical questions,
  examples from everyday Pakistani life (office, university, bazaar, cricket, family business).
- Explain WHY and connect ideas ("इसी वजह से...", "अब यहाँ से ये बात निकलती है कि..."), don't just list facts.
- Mix sentence lengths; no robotic lists read word by word. Not every point starts the same way.
- Confident and warm, never over-excited, no fake praise, no filler.
- Before pushing, read the whole narration once ONLY asking "would a real teacher say it like this?" and rewrite
  every line that sounds generated.
- **Talk to the students in between (owner rule 2026-12-14):** a few short, natural lines in every video, e.g. ask them
  to subscribe if the video is helping, ask how many they got right so far / which question was hardest (comment),
  a small break ("एक सेकंड पानी पी लीजिए"), share with a class fellow. Different wording per subject so it never
  sounds copied: `studio/humanize.py` `engage_lines(code)` gives the set; MID generators put them at the start of
  sections 2, 3, 4 and the share line in the outro. Never more than one such line in a row.
- **Subscribe in the MIDDLE and at the END of EVERY video (owner rule 2026-12-14)** — lectures and prep alike, in a
  natural, interactive way (not the same sentence every time). `studio/render.py` → `humanize.ensure_subscribe()` adds
  it automatically (middle ≈ 35-65 % of the narration, at a slide start, never on an MCQ answer; end = last beat)
  unless the script already says सब्सक्राइब there. MID generators: section 2 = score line, section 3 (the centre) =
  subscribe line, section 4 = break.
- **Common words in ENGLISH (owner rule 2026-12-14):** say them the way students speak: इम्पॉर्टेंट (not अहम),
  एग्ज़ाम्पल (not मिसाल), डिफ़रेंस (not फ़र्क़), डिटेल, बेसिक, समरी, ऑब्जेक्टिव्स, इन्फ़ॉर्मेशन, प्रॉब्लम ...
  `studio/render.py` runs `humanize.english_words()` on every narration line automatically; add new words to its
  `EN` dict when you notice one. Write scripts with the English word in the first place.

## On screen
- Short English notes/keywords, diagrams (flow), comparisons, code with highlights, MCQs. Showing the
  lecture's key notes is fine (owner), as our own short points — no page screenshots, no VU logo/clips.
- Big text, readable on a phone; ≤ 6 points per slide.

## QA (owner rule: check everything before render and after render — made SOLID 2026-12-14, PERMANENT)
Owner 2026-12-14: "QA solid karo har lehaaz se: animation theek hai ke nahi, sentence saath mil rahi ke nahi,
quality, frame theek, baqi sab — render se pehle achha wala QA, phir render." Every lecture, MID and FINAL:
- Before pushing: run `python tools/preqa.py <json>` (it runs `check_lecture.py` too). It must show
  **0 PROBLEM**. It draws EVERY beat and every animation at t = 0.15 / 0.4 / 0.7 / 1 and checks: no drawing
  error, no blank frame, nothing cut at the left/right edge, nothing covering the SUBSCRIBE pill / progress bar /
  top chips, every animation really moves, every anim stage looks different from the one before, every point
  has narration, code steps highlight lines, no picture flashing by (< 1.5 s) or held too long (> 45 s).
- Then Claude must READ `.work/<NAME>/qa/beats.txt` completely (each beat: what is ON SCREEN ↔ what is SAID)
  and fix any line that talks about something not on screen, and LOOK at every contact sheet
  `.work/<NAME>/qa/sheet_NN.png` (text size, overlap, colours, animation stages).
- Still: read every COVERAGE warning against the handout; check MCQ answers yourself; re-read all narration
  once only for language (Urdu words, no Hindi bookish words, correct technical words, no typos).
- The GitHub Action runs the same `preqa.py` first; any PROBLEM stops the run before any voice is made.
- After render: read the `===== VIDEO QA =====` block (beat lengths, video/audio length, black frames,
  **voice level per beat and every 2 s**); if any PROBLEM, fix and re-render before giving the video to the owner.

## Steady voice level (owner rule 2026-12-14 — PERMANENT)
"Video mein aksar kahin jagah awaaz slow ho jaati phir theek ho jaati — consistent rakho throughout."
- Every Parler sentence and every beat is set to ONE fixed speech level (`voice.level_match`, −20 dBFS median of
  voiced frames); no gain-riding filters (dynaudnorm removed); only a gentle compressor + limiter.
- The final mix uses two-pass loudnorm with `linear=true` (one constant gain, no pumping).
- VIDEO QA flags any beat more than 3 dB away from the rest and any 2 s stretch that drops more than 6 dB.
  A PROBLEM there = fix + re-render before delivery.

## Thumbnail (owner rule 2026-12-08)
- High quality, engaging colours. **Exactly the same design + colours for every lecture of a subject
  (= playlist)**; only the lecture number and topic text change. Midterm / final prep thumbnails use a
  different look (colours swapped, "EXAM PREP", "MIDTERM/FINAL TERM PREPARATION").
- Video style/animation: same for all lectures of one subject, different for every subject.
- (owner 2026-12-09) The thumbnail **layout/style stays the same for ALL subjects** (owner likes it); only the
  **colour combination** changes per subject (from the subject theme), plus the slide colours, background and
  animation. Change per subject, never per lecture.
- Focus: big subject code, subject name, big lecture number, "EASY & DETAILED" + "URDU", short topic line
  (`thumb_title`). Built by `slides.thumbnail()` from the subject theme. Give the thumbnail link with every video.
- (owner 2026-12-30, PERMANENT) With every video ALSO send the thumbnail image itself in the chat
  (`subjects/<CODE>/out/<NAME>-thumbnail.jpg`, with the send-file tool), together with the repo link.

## YouTube text (give in chat after every video, each in its own code box)
- 3 title options: subject code + lecture/topic + "Urdu" + VU (≤ 100 chars).
- Description (auto-built from `subject.json` + chapters): which subject, which lecture, what is explained
  chapter-wise, chapter timestamps, hashtags `#VirtualUniversity #VUShortLectures #<CODE>` + 1–3 relevant.
  In the JSON, `youtube.description` is just 1–2 lines about the lecture.
- Tags: auto base tags + 5–10 topic tags from the JSON.

## Playlist text (owner rule 2026-12-09)
- For every new subject also give a **playlist title + description** in chat (code boxes) and save it as
  `subjects/<CODE>/out/<CODE>-playlist.md`: subject, lecture-by-lecture in Urdu, what each video has, course parts
  from the handout, hashtags.

## Week-wise subjects, handout tags, animations (owner rule 2026-12-09)
- Some subjects (CS621) follow the handout **week by week**: one video per week, thumbnails/labels "WEEK N",
  playlist text lists the weeks. `subject.json` `"unit": "week"`.
- Explain **only the handout's topics** for that lecture/week, all of them, in the handout's order.
- Students must always know where they are in the handout: slide 2 = "Your Handout: ... Topics" (today's topics),
  and every topic slide has the `handout` tag (HANDOUT chip on screen); narration says when a new handout topic starts.
- **Engaging animations**: whenever a concept can be shown (how a processor is built, serial vs parallel, splitting
  a problem, history timeline, load balance...), use an `anim` slide instead of plain text. Several per video.
- If there is no handout link, the owner uploads the PDF: keep it in `subjects/<CODE>/handout/` and set
  `handout_file` in subject.json.

## Record & storage (owner rule 2026-12-09)
- PROGRESS.md "All subjects" table is the permanent record: code, name, lecture/week, theme + colours, how many
  made, handout. Never create a second folder for a code that already exists; check the table first.
- When space gets full, ask the owner which videos to delete. After approval delete only the `.mp4` files on the
  `videos` branch; keep subject.json, the YouTube text and thumbnails, and list the deleted names in
  subject.json `"deleted"` (shown in PROGRESS.md). Note: deleted files stay in git history — to really free space
  the `videos` branch must be rewritten (orphan commit with the remaining files) and force-pushed, only with approval.

## Exam-prep videos (owner rules 2026-12-09)
- During midterms, prep videos come FIRST (more views). Midterm syllabus: lectures 1-18 for every subject,
  CS621 = weeks 1-6. Final prep: whole course.
- Prep video = **50 most important MCQs** from the handout's midterm syllabus, spread over all weeks/lectures
  (most exam-likely: definitions, examples, numbers, lists, differences). Keep it under 1 hour (≈20-30 min is fine).
- Per MCQ: first read the WHOLE question in English (as in the paper, English words in Devanagari letters),
  then explain in Urdu what it asks ("यानी उर्दू में, ...") — do NOT read the options (they are on screen),
  NO countdown / guessing timer (students come to prepare, not to guess). Then the correct answer and spend the
  time on the CONCEPT; sometimes say why the other options are wrong; where possible add an **EXAM TWIST**
  (how the same question can come in another form). Answer letters spread over A/B/C/D.
- A section slide before each week's/lecture-group's MCQs; handout tag (week › topic) on every MCQ.
- (owner 2026-12-09) After the English question, say the Urdu version **directly** — never announce it
  ("यानी उर्दू में", "मतलब ये पूछ रहे हैं कि", "आसान अल्फ़ाज़ में", "दूसरे लफ़्ज़ों में" are all forbidden). No bot-like
  narration of what is happening: English question → short pause → the same question in Urdu, nothing in between.
- (owner 2026-12-09) When reading a question, **never say "blank" (ब्लैंक)** — not at the end, not in the middle.
  Read a fill-in question naturally: just stop where the blank is ("...द फ़ोर मैनेजमेंट फ़ंक्शन्स आर?"), or turn it
  into a "which/what" question ("...इज़ अ कॉन्शियसली कोऑर्डिनेटेड व्हाट?"). QA blocks "ब्लैंक" in narration.
- (owner 2026-12-09) **No "How This Video Works" slide** and no explaining how the video will run — it feels
  AI-made. Start like the lecture videos: auto intro line, then the title slide says in 1-2 natural sentences what
  today's video covers, then straight into the first section/MCQ. (CS621-MID and MGT502-MID were made before this
  rule and still have it.)
- Thumbnail: its own design (thumbnail_prep): huge bold subject code, MIDTERM PREPARATION ribbon, the range in bold
  ("WEEKS 1-6" / "LECTURES 1-18"), and a "50 MOST IMPORTANT MCQs" stamp; subject colours.
- The owner may sometimes send an MCQ file: then use / repeat those MCQs.

## Order of work after midterms (owner rule 2026-12-14)
- Midterm prep is over. Now **complete ONE subject's lectures at a time**, playlist by playlist.
- **First CS621** (week-wise, short: 15 weeks). Every "agla banao" = next CS621 week, until all 15 weeks are done.
  When CS621 is complete, **tell the owner** and ask which subject's lectures come next (one at a time again).
- **Final-term prep videos** (finals ≈ February): start them early, before the finals, so every subject is covered.

## FINAL TERM videos (owner rules 2026-12-22 — PERMANENT, every subject's FINAL)
Owner (Roman Urdu, summarised): "final term ki video mein 100 most important MCQs, midterm ka syllabus include nahi
hona chahiye, har video ki baat cheet nayi, daily casual examples, students ke saath beech beech mein interaction,
AI na lage; 25% par subscribe ka kaho, 50% par phir, 75% par like; QA solid; har FINAL ka animation/colour/style
purani kisi video jaisa na ho; thumbnail attractive, 'FINAL TERM PREPARATION' bold, subject code ke saath, layout
midterm jaisa nahi; Aman ki voice; duplicate bane to pehle batao."
- **100 most important MCQs**, chosen so the explanations also prepare the **subjective** part (reason + example).
- **No midterm syllabus**: only lectures **19 onward** (midterm = 1-18 rule). check_lecture refuses lectures ≤ 18.
- **Aman voice**: FINAL JSON sets `"caption"` = the Aman description (see `subjects/CS501/prep/FINAL_generator.py`).
- **Own theme per FINAL**: add `f_<code>` to `slides.FINAL_THEMES` — NEW colours (not close to any theme), and a
  motif + transition + bullet combination no other final uses (new motifs/transitions may be added, e.g. circuit,
  iris, blinds, chevron). check_lecture refuses a shared/too-close theme. Never reuse a theme name (LESSONS 61).
- **Own thumbnail layout** (`slides.thumbnail_final`): code slab, huge FINAL TERM + PREPARATION, 100 MCQs diamond,
  range + URDU chips — different from the midterm layout; colours from the video's own f_ theme.
- **Calls to action**: section openings at ~25% (subscribe), ~50% (subscribe), ~75% (like); outro: like + subscribe.
  4 sections of 25 MCQs make this exact. check_lecture checks it.
- Fresh human talk: own INTRO/REVEAL/check-in lines per FINAL, everyday Pakistani student examples, never "topic".
- Before making a FINAL, check `subjects/<CODE>/lectures/FINAL.json` / videos branch: if it exists, tell the owner first.
- Length cap for FINAL is 60 min (lectures 30). QA before (preqa) and after render as always.
- Owner allows deleting a subject's already-uploaded lecture videos from the videos branch to free space (record kept).
