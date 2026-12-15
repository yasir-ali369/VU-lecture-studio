"""Full QA BEFORE render (owner rule 2026-12-14, permanent): nothing goes to the voice/render step until the
script, every frame, every animation and the narration-to-visual match have been checked.

    python tools/preqa.py subjects/CS501/lectures/L07.json [more.json ...]

Checks (PROBLEM = must fix, warn = look at it):
  1. script QA  (tools/check_lecture.py: language, voice clarity, talk-with-students, MCQs, coverage ...)
  2. every beat is drawn without an error (all slide types, every animation at t = 0.15 / 0.4 / 0.7 / 1)
  3. frames: not blank; no content running into the left/right margins; nothing covering the SUBSCRIBE pill,
     the progress bar or the top chips (frame is compared with the clean background + chrome)
  4. animations really move (t = 0.15 differs from t = 1) and every stage looks different from the one before
  5. narration ↔ visual: points/summary have one narration per item, code steps highlight existing lines,
     an anim stage exists for every step, beats are not too short (< 1.5 s) or one picture held too long (> 45 s)
  6. writes .work/<NAME>/qa/beats.txt (beat → what is on screen → what is said) and contact sheets
     qa/sheet_NN.png — Claude must READ beats.txt and LOOK at the sheets before pushing (CLAUDE.md step 5).
Exit code 1 if there is any PROBLEM.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from studio import render as R          # noqa: E402
from studio import slides as S          # noqa: E402
from studio import voice as V           # noqa: E402

ANIM_TS = (0.15, 0.4, 0.7)


def _arr(im):
    return np.asarray(im.convert("RGB"), dtype=np.int16)


def content_mask(frame, ref, thr=28):
    """Pixels where the slide drew something over the clean background + chrome."""
    return np.abs(_arr(frame) - _arr(ref)).max(axis=2) > thr


def chrome_zones():
    """Rectangles that belong to the chrome (content must not cover them)."""
    W, H = S.W, S.H
    return {"SUBSCRIBE pill": (W - 380, H - 90, W - 52, H - 30), "progress bar": (0, H - 12, W, H),
            "top bar": (52, 34, 1100, 100)}


def visible_text(s, beat):
    """What is on screen for this beat, as plain text (for the beat sheet)."""
    kind, a = beat["draw"][0], beat["draw"][1:]
    t = s.get("type")
    if kind == "points":
        pts = s.get("points", [])
        i = a[1] if len(a) > 1 and a[1] is not None and a[1] >= 0 else (a[0] - 1 if a else 0)
        if 0 <= i < len(pts):
            p = pts[i]
            return (p.get("text", "") + (" | " + p["detail"] if p.get("detail") else "")) if isinstance(p, dict) else str(p)
        return s.get("heading", "")
    if kind == "summary":
        pts = s.get("points", [])
        return pts[a[0] - 1] if a and 0 < a[0] <= len(pts) else s.get("heading", "")
    if kind == "code":
        st = (s.get("steps") or [{}])[a[0]] if s.get("steps") else {}
        lines = s.get("code", "").split("\n")
        hl = []
        for x in st.get("lines", []):
            rng = range(x[0], x[1] + 1) if isinstance(x, list) else [x]
            hl += [lines[k - 1].strip() for k in rng if 0 < k <= len(lines)]
        return " / ".join(hl)[:160] + (f"  [note: {st['note']}]" if st.get("note") else "")
    if kind == "flow":
        steps = s.get("steps", [])
        i = a[1] if len(a) > 1 and a[1] is not None and a[1] >= 0 else a[0] - 1
        return steps[i].get("label", "") if 0 <= i < len(steps) else s.get("heading", "")
    if kind == "anim":
        return f"{s.get('preset')} stage {a[0]}"
    if kind in ("mcq", "mcqp"):
        return s.get("question", "") + ("  → answer: " + s["options"][s["answer"]] if (a and a[0] in (True, "a")) else "")
    if t == "definition":
        return s.get("term", "")
    if t == "compare":
        return f"{s['left']['title']}  vs  {s['right']['title']}"
    return s.get("heading", "") or s.get("label", "")


def missing_glyphs(lec):
    """On-screen characters the slide fonts cannot draw (they show up as empty boxes)."""
    texts = []

    def walk(x, key=""):
        if isinstance(x, str):
            if key not in ("say", "reveal_say", "say_after", "preset", "type", "anim", "lang"):
                texts.append(x)
        elif isinstance(x, dict):
            for k, v in x.items():
                walk(v, k)
        elif isinstance(x, list):
            for v in x:
                walk(v, key)
    walk(lec.get("slides", []))
    chars = {c for t in texts for c in t if ord(c) > 127}
    bad = set()
    for fam in ("medium", "semibold", "bold"):
        f = S.font(fam, 40)

        def bm(c):
            im = Image.new("L", (90, 90))
            ImageDraw.Draw(im).text((10, 10), c, font=f, fill=255)
            return im.tobytes()
        notdef = bm("\U000F0000")
        bad |= {c for c in chars if bm(c) == notdef}
    return sorted(bad)


def sheet(frames, labels, out, cols=4, w=480):
    h = int(w * S.H / S.W)
    rows = (len(frames) + cols - 1) // cols
    img = Image.new("RGB", (cols * w, rows * (h + 34)), (10, 10, 14))
    d = ImageDraw.Draw(img)
    f = S.font("semibold", 16)
    for k, (fr, lb) in enumerate(zip(frames, labels)):
        x, y = (k % cols) * w, (k // cols) * (h + 34)
        img.paste(fr.resize((w, h)), (x, y))
        d.text((x + 6, y + h + 4), lb[:44], font=f, fill=(230, 230, 230))
    img.save(out)


def check(path):
    problems, warns = [], []
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "check_lecture.py"), str(path)],
                       capture_output=True, text=True)
    print(r.stdout.strip())
    if r.returncode != 0:
        problems.append("script QA (check_lecture) has ERRORS — fix them first")
    lec, cfg, sub, vcfg, beats = R.prepare(Path(path).resolve())
    S.set_theme(lec.get("theme") or sub["theme"])
    meta = dict(subject=lec["subject"], lecture=lec["lecture"], channel=cfg.get("channel_name", ""), unit=R.unit_of(lec))
    name = R.lecture_name(lec)
    qa = ROOT / ".work" / name / "qa"
    qa.mkdir(parents=True, exist_ok=True)
    for old in qa.glob("*"):
        old.unlink()
    mg = missing_glyphs(lec)
    if mg:
        problems.append("characters the font cannot draw (they show as boxes): " + " ".join(mg) +
                        " — write them another way (e.g. floor(n/2), log base 4)")
    zones = chrome_zones()
    sheet_frames, sheet_labels, lines = [], [], []
    prev_anim = {}
    est = []
    for i, b in enumerate(beats):
        s = lec["slides"][b["slide"]]
        prog = i / max(1, len(beats) - 1)
        where = f"beat {i} (slide {b['slide'] + 1} {b['draw'][0]})"
        try:
            fr = R.draw(meta, lec, b, prog)
        except Exception as e:                       # noqa: BLE001
            problems.append(f"{where}: drawing failed: {e!r}")
            continue
        ref = S.chrome(S.background(), dict(meta, handout=s.get("handout")), prog)
        m = content_mask(fr, ref)
        if np.asarray(fr.convert("L")).std() < 6:
            problems.append(f"{where}: frame is (almost) blank")
        band = m[130:S.H - 130]
        if band[:, :34].sum() > 60 or band[:, S.W - 34:].sum() > 60:
            problems.append(f"{where}: content runs into the left/right edge (cut off?)")
        for zname, (x1, y1, x2, y2) in zones.items():
            if b["draw"][0] in ("title", "outro") and zname == "top bar":
                continue
            if m[y1:y2, x1:x2].sum() > 120:
                problems.append(f"{where}: something is drawn over the {zname}")
        # animation really moves, and each stage is new
        if b["draw"][0] == "anim" or (b["draw"][0] in R.ANIMATED and b["draw"][1] != "a"):
            try:
                early = R.draw(meta, lec, b, prog, ANIM_TS[0])
                for tt in ANIM_TS[1:]:
                    R.draw(meta, lec, b, prog, tt)
            except Exception as e:                   # noqa: BLE001
                problems.append(f"{where}: animation failed mid-way: {e!r}")
                early = fr
            if b["draw"][0] == "anim":
                if np.abs(_arr(early) - _arr(fr)).max() < 30:
                    warns.append(f"{where}: animation does not move (t=0.15 looks like t=1)")
                key = b["slide"]
                if key in prev_anim and np.abs(_arr(prev_anim[key]) - _arr(fr)).max() < 30:
                    problems.append(f"{where}: this anim stage looks the same as the previous one "
                                    f"(stage number wrong / not supported by the preset?)")
                prev_anim[key] = fr
        # narration ↔ visual
        say = b.get("say") or ""
        sec = V.est_seconds(say, vcfg.get("speed", 1.25)) if say.strip() else float(b.get("silent", 1.0))
        est.append(sec)
        if say.strip() and sec < 1.5:
            warns.append(f"{where}: very short narration ({sec:.1f}s) — the picture flashes by")
        if b["draw"][0] not in ("mcqp",) and sec > 45:
            warns.append(f"{where}: one picture held ~{sec:.0f}s — split the narration or add a step")
        vis = visible_text(s, b)
        lines.append(f"[{i:03d}] {R.fmt_ts(sum(est[:-1]))}  {b['draw'][0]:<10} SCREEN: {vis}\n"
                     f"       SAYS:   {say}\n")
        sheet_frames.append(fr)
        sheet_labels.append(f"{i}: {vis}")
    # structure: one narration per point / summary item, code highlights, anim stages
    for si, s in enumerate(lec["slides"]):
        t = s.get("type")
        if t == "summary":
            says = R.as_list(s.get("say"))
            if len(says) not in (1, len(s.get("points", []))):
                warns.append(f"slide {si + 1} summary: {len(says)} narration pieces for {len(s['points'])} points")
        if t == "points":
            for p in s.get("points", []):
                if isinstance(p, dict) and not p.get("say"):
                    problems.append(f"slide {si + 1}: point without narration: {p.get('text', '')[:40]}")
        if t == "code":
            for k, st in enumerate(s.get("steps", [])):
                if not st.get("lines"):
                    warns.append(f"slide {si + 1} code step {k + 1}: no highlighted lines — the eye has nowhere to go")
    (qa / "beats.txt").write_text("\n".join(lines), encoding="utf-8")
    for k in range(0, len(sheet_frames), 16):
        sheet(sheet_frames[k:k + 16], sheet_labels[k:k + 16], qa / f"sheet_{k // 16:02d}.png")
    print(f"== PRE-RENDER QA {name}: {len(beats)} beats, ~{sum(est) / 60:.1f} min, "
          f"{len(problems)} problems, {len(warns)} warnings")
    for p in problems:
        print("  PROBLEM:", p)
    for w in warns:
        print("  warn:   ", w)
    print(f"  review: {qa / 'beats.txt'}  +  {len(range(0, len(sheet_frames), 16))} contact sheet(s) in {qa}")
    return problems


def main():
    bad = False
    for p in sys.argv[1:]:
        bad |= bool(check(p))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
