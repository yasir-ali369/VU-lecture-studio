"""Split a VU handout PDF into one text file per lecture.

Usage:
    python tools/split_handout.py subjects/CS506/handout.pdf

Writes subjects/<CODE>/text/L01.txt, L02.txt ... and subjects/<CODE>/text/index.json
(lecture number -> first heading line + size). The handout's table of contents also says
"Lecture 1, Lecture 2..." so for every number the LONGEST section is kept (the real one).
Always open index.json and spot-check a couple of files: handouts differ between subjects.
"""
import json
import re
import sys
from pathlib import Path

from pypdf import PdfReader

PAT = re.compile(r"^\s*(?:Lecture|Lesson|Lec\.?)\s*(?:No\.?|Number|#)?\s*[:\-]?\s*0*(\d{1,3})\b",
                 re.IGNORECASE | re.MULTILINE)


def main():
    pdf = Path(sys.argv[1])
    out = pdf.parent / "text"
    out.mkdir(exist_ok=True)
    pages = [p.extract_text() or "" for p in PdfReader(str(pdf)).pages]
    full = "\n".join(pages)
    (out / "full.txt").write_text(full, encoding="utf-8")
    marks = [(m.start(), int(m.group(1))) for m in PAT.finditer(full)]
    best = {}
    for i, (pos, num) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(full)
        chunk = full[pos:end].strip()
        if num not in best or len(chunk) > len(best[num]):
            best[num] = chunk
    index = {}
    for num in sorted(best):
        chunk = best[num]
        if len(chunk) < 400:      # too small to be a real lecture (TOC line)
            continue
        (out / f"L{num:02d}.txt").write_text(chunk, encoding="utf-8")
        lines = [ln.strip() for ln in chunk.splitlines() if ln.strip()]
        index[f"L{num:02d}"] = {"first_lines": lines[:3], "chars": len(chunk)}
    (out / "index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{len(pages)} pages, {len(index)} lectures found -> {out}")
    if not index:
        print("No 'Lecture N' headings found. Read text/full.txt and split by the handout's own headings.")


if __name__ == "__main__":
    main()
