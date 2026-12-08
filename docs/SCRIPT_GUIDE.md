# Lecture JSON format

File: `subjects/<CODE>/lectures/LNN.json` (e.g. `L05.json`; prep videos `MID.json`, `FINAL.json`).
Full working example: `subjects/CS506/lectures/L00-sample.json`.

```json
{
  "subject": "CS506",
  "lecture": 5,                       // number, or "MID" / "FINAL"
  "title": "JDBC: Connecting Java to a Database",
  "thumb_title": "JDBC Explained Easy",   // short (3-6 words) for the thumbnail
  "slides": [ ... ],
  "youtube": { "titles": [3 strings], "description": "...", "tags": [...], "hashtags": [...] }
}
```

`say` = Urdu narration for that moment. Keep each piece 1–4 sentences; the screen changes with each piece.
`chapter` (optional on any slide) = YouTube chapter name; defaults to the slide heading.

## Slide types

| type | fields | how it plays |
|---|---|---|
| `title` | `heading`, `sub`, `say` | opening, 1 piece |
| `points` | `heading`, `points: [{text, detail?, say}]`, `say_after?` | bullets appear one by one, active one highlighted |
| `flow` | `heading`, `steps: [{label, sub?, say}]`, `caption?`, `say_after?` | boxes with arrows appear one by one (processes, architecture) |
| `definition` | `term`, `meaning`, `example?`, `heading?`, `say` | one key term, big |
| `code` | `heading`, `lang` (java, python, html, sql, js, cpp...), `code`, `steps: [{lines: [3] or [[4,6]], note?, output?, say}]` | highlights lines step by step, side note + output box |
| `compare` | `heading`, `left: {title, items}`, `right: {title, items}`, `say` (string or list) | two cards (X vs Y) |
| `mcq` | `question`, `options` (4), `answer` (0-3), `say`, `reveal_say`, `think?` (sec, default 4) | question → pause → answer turns green |
| `summary` | `heading?`, `points`, `say` (list same length as points = one by one) | quick revision ticks |
| `outro` | `heading?`, `next`, `say` | subscribe screen |

`say` can be a list on `title`, `definition`, `compare`, `outro` → same slide stays while each piece plays.

## Good script shape (10–20 min)
1. `title` — what we'll learn today + "quiz at the end, watch till the end"
2. per topic: `points` / `definition` / `flow` / `compare` (+ real-life example in the narration)
3. coding: `code` with 3–6 steps, last step shows `output`
4. exam tips inside narration ("یہ exam میں اکثر آتا ہے")
5. 3–5 `mcq`, then `summary`, then `outro`

## On-screen text sizes
- heading ≤ ~45 chars, point text ≤ ~60 chars, detail ≤ ~70 chars, code ≤ 22 lines and ≤ ~70 chars wide.
