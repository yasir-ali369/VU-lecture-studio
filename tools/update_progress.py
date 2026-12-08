"""Keep the record of what is made (owner: "record rakhna kitne ban gaye").

    python tools/update_progress.py [--done subjects/CS501/lectures/L01.json ...]

--done marks those lectures as made in subject.json (date + length). Then PROGRESS.md (repo root) is rebuilt
from every subjects/*/subject.json. REPO_KB env (repo size from the GitHub API) adds a storage line.
"""
import datetime
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
STORAGE_WARN_GB = 4.0   # GitHub repos should stay under ~5 GB: above this, ASK the owner before deleting anything


def mark_done(paths):
    from studio.render import lecture_name
    today = datetime.date.today().isoformat()
    for p in paths:
        lec = json.loads(Path(p).read_text(encoding="utf-8"))
        sp = ROOT / "subjects" / lec["subject"] / "subject.json"
        sub = json.loads(sp.read_text(encoding="utf-8"))
        name = lecture_name(lec)
        md = ROOT / "subjects" / lec["subject"] / "out" / f"{name}-youtube.md"
        length = ""
        if md.exists():
            m = re.search(r"Video length: ([0-9:]+)", md.read_text(encoding="utf-8"))
            length = m.group(1) if m else ""
        key = name.split("-", 1)[1]           # L01 / MID / FINAL
        entry = f"done {today}" + (f" ({length})" if length else "")
        if key in ("MID", "FINAL"):
            sub.setdefault("prep", {})[key] = entry
        else:
            sub.setdefault("lectures", {})[key] = entry
        sp.write_text(json.dumps(sub, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def build():
    repo = os.environ.get("GITHUB_REPOSITORY", "yasir-ali369/VU-lecture-studio")
    lines = ["# Progress record", "",
             "Auto-updated after every render. Har subject = ek playlist (videos branch par alag folder).", ""]
    for sp in sorted((ROOT / "subjects").glob("*/subject.json")):
        sub = json.loads(sp.read_text(encoding="utf-8"))
        code = sub.get("code", sp.parent.name)
        total = sub.get("total_lectures", "?")
        lecs = sub.get("lectures", {})
        done = sorted(k for k, v in lecs.items() if str(v).startswith("done"))
        nums = sorted(int(k[1:]) for k in done if k[1:].isdigit())
        nxt = next((i for i in range(1, (total if isinstance(total, int) else 99) + 1) if i not in nums), None)
        lines += [f"## {code} — {sub.get('name', '')}", "",
                  f"- Handout: {sub.get('handout_url', '-')}",
                  f"- Theme: {sub.get('theme', '(picked on first render)')}",
                  f"- Lectures made: **{len(nums)} / {total}**" + (f" — next: Lecture {nxt}" if nxt else ""),
                  f"- Midterm prep: {sub.get('prep', {}).get('MID', 'not started')} | "
                  f"Final prep: {sub.get('prep', {}).get('FINAL', 'not started')}",
                  f"- Videos: https://github.com/{repo}/tree/videos/{code}", ""]
        if done:
            lines += ["| Lecture | Status |", "|---|---|"] + [f"| {k} | {lecs[k]} |" for k in done] + [""]
    kb = os.environ.get("REPO_KB")
    if kb and kb.isdigit():
        gb = int(kb) / 1024 / 1024
        lines += ["## Storage", "", f"- Repo size: {gb:.2f} GB (GitHub limit ~5 GB)"]
        if gb > STORAGE_WARN_GB:
            lines += ["- **Space is getting full: ask the owner which old videos to delete. Never delete without asking.**"]
        lines.append("")
    (ROOT / "PROGRESS.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--done":
        mark_done(args[1:])
    build()
    print((ROOT / "PROGRESS.md").read_text(encoding="utf-8"))
