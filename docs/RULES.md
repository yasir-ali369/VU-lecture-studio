# Owner rules (always follow)

## Videos
- **One video per lecture**, lecture by lecture, in a playlist per subject.
- Short: VU's own lectures are ~1 hour; ours explain the same lecture in **as little time as it needs —
  usually 10–20 min, never more than 30 min.** A small lecture can be 6–8 min.
- Cover **all important topics** of the lecture (not every sentence). Explain like a senior student who
  makes it easy: main concept → simple real-life example → exam tip.
- Most subjects are **coding subjects**: show the code on screen and explain it line by line (`code` slide
  with steps), show the output. Keep each code block ≤ 22 lines; split longer code.
- Every lecture ends with: 3–5 MCQs (`mcq`), Quick Revision (`summary`), outro with the next lecture's topic.
- Also make a **midterm preparation** and a **final term preparation** video per subject.

## Voice and language
- Voice: **male**, `ur-PK-AsadNeural` (AI voice is the owner's choice).
- Language: **modern, everyday Urdu** — the way students talk today. Not traditional/bookish Urdu.
  - Keep technical words in English: variable, loop, class, object, method, compile, memory, output,
    server, database, request, function, error, etc.
  - Short sentences. Friendly: "دوستو", "چلیں اب دیکھتے ہیں", "یہ بہت important ہے".
  - Avoid words like: علاوہ ازیں، بایں ہمہ، مذکورہ، درحقیقت، ماحصل، بنابریں، مزید برآں، ملاحظہ فرمائیے
    (`tools/check_lecture.py` flags the common ones).
- Narration is written in Urdu letters; English terms stay in English letters (e.g. `JVM اسے run کرتی ہے`).
  If the voice test shows Urdu-letter English sounds better, update this line and `docs/LESSONS.md`.
- Never read the handout word by word. Explain in our own words with our own examples
  (YouTube does not pay for copied/mass-produced content).

## On screen
- Short English notes/keywords of the topic, diagrams (flow), comparisons, code with highlights, MCQs.
- Showing the lecture's key notes is fine (owner's decision), but as our own short points — no page
  screenshots, no VU logo, no clips from VU's videos.
- Text must be big and readable on a phone. Max ~6 points per slide.

## YouTube text (give in chat, each in its own code box)
- 3 title options: subject code + topic + "Urdu" + VU/Virtual University (≤ 100 chars),
  e.g. `CS506 Lecture 5 in Urdu | JDBC Explained Easy | VU`.
- Description: one line about the video, "In this video:" bullet list, auto chapters, 3–5 hashtags.
- 10–15 tags: `<code>`, `<code> lecture N`, `<code> urdu`, `<code> short lectures`, `vu <code>`,
  `virtual university <code>`, topic words, `<code> midterm preparation` / `final term preparation`.

## Delivery
- MP4 (1080p) via the GitHub Release download link + thumbnail. Don't paste the video in chat.
