"""QA check for a lecture JSON before rendering. Exit code 1 = must fix.

Usage:
    python tools/check_lecture.py subjects/CS506/lectures/L01.json [more.json ...]
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from studio.voice import est_seconds  # noqa: E402

TYPES = {"title", "points", "flow", "definition", "code", "compare", "mcq", "summary", "outro"}

# Owner rule: modern, everyday Urdu. These bookish words must be replaced (see docs/RULES.md).
BOOKISH = {
    "علاوہ ازیں": "اس کے علاوہ", "بایں ہمہ": "پھر بھی", "مذکورہ": "یہ / اوپر والا", "درحقیقت": "اصل میں",
    "ماحصل": "نتیجہ / result", "بنابریں": "اس لیے", "چنانچہ": "تو / اس لیے", "لہٰذا": "اس لیے",
    "عمل درآمد": "implement", "مرحلہ وار": "step by step", "مزید برآں": "اس کے علاوہ", "اغلب": "شاید",
    "ازحد": "بہت", "بخوبی": "اچھی طرح", "قبل ازیں": "پہلے", "بعد ازاں": "بعد میں", "مابین": "کے بیچ",
    "تصور کیجیے": "سوچیں", "ملاحظہ فرمائیے": "دیکھیں", "اختتام پذیر": "ختم", "آغاز کرتے ہیں": "شروع کرتے ہیں",
    "حاصل کلام": "خلاصہ یہ ہے", "بیان کردہ": "بتایا گیا", "استعمال میں لایا": "use کیا", "معاونت": "help",
}


def says(s):
    out = []
    for k in ("say", "reveal_say", "say_after"):
        v = s.get(k)
        out += v if isinstance(v, list) else ([v] if v else [])
    for key in ("points", "steps"):
        for p in s.get(key, []) or []:
            if isinstance(p, dict) and p.get("say"):
                out.append(p["say"])
    return out


def check(path):
    errs, warns = [], []
    lec = json.loads(Path(path).read_text(encoding="utf-8"))
    for k in ("subject", "lecture", "title", "slides", "youtube"):
        if k not in lec:
            errs.append(f"missing '{k}'")
    total = 0.0
    for i, s in enumerate(lec.get("slides", [])):
        t = s.get("type")
        where = f"slide {i + 1} ({t})"
        if t not in TYPES:
            errs.append(f"{where}: unknown type")
            continue
        texts = says(s)
        if t != "mcq" and not texts:
            errs.append(f"{where}: no narration ('say')")
        for tx in texts:
            total += est_seconds(tx) + 0.45
            if len(tx) > 700:
                warns.append(f"{where}: one narration piece is very long ({len(tx)} chars) - split it")
            for bad, good in BOOKISH.items():
                if bad in tx:
                    errs.append(f"{where}: bookish word '{bad}' -> use '{good}'")
        if t == "mcq":
            if not (0 <= s.get("answer", -1) < len(s.get("options", []))):
                errs.append(f"{where}: answer index out of range")
            if not s.get("say") or not s.get("reveal_say"):
                errs.append(f"{where}: needs 'say' and 'reveal_say'")
            total += s.get("think", 4)
        if t == "code":
            n = len(s.get("code", "").rstrip("\n").split("\n"))
            if n > 22:
                warns.append(f"{where}: {n} code lines - more than ~22 gets too small, split the code")
            for st in s.get("steps", []):
                for a in st.get("lines", []):
                    nums = range(a[0], a[1] + 1) if isinstance(a, list) else [a]
                    if any(x < 1 or x > n for x in nums):
                        errs.append(f"{where}: highlight line {a} outside 1..{n}")
        if t == "points" and len(s.get("points", [])) > 6:
            warns.append(f"{where}: more than 6 points - split into two slides")
    slides = lec.get("slides", [])
    if slides and slides[0].get("type") != "title":
        warns.append("first slide should be 'title'")
    if slides and slides[-1].get("type") != "outro":
        warns.append("last slide should be 'outro'")
    if not any(s.get("type") == "mcq" for s in slides):
        warns.append("no MCQ - every lecture should end with 2-5 MCQs")
    yt = lec.get("youtube", {})
    if len(yt.get("titles", [])) != 3:
        warns.append("youtube.titles should have exactly 3 options")
    for t in yt.get("titles", []):
        if len(t) > 100:
            errs.append(f"title over 100 chars: {t}")
    mins = total / 60
    if mins > 30:
        errs.append(f"estimated {mins:.1f} min - max is 30 min, cut or split the lecture")
    return errs, warns, mins


def main():
    bad = False
    for p in sys.argv[1:]:
        errs, warns, mins = check(p)
        print(f"== {p}: ~{mins:.1f} min estimated")
        for e in errs:
            print("  ERROR:", e)
        for w in warns:
            print("  warn: ", w)
        bad |= bool(errs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
