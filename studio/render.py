"""Render one lecture JSON into an MP4 + thumbnail + YouTube text.

Usage:
    python -m studio.render subjects/CS506/lectures/L01.json            # real voice (GitHub Actions)
    PREVIEW=1 python -m studio.render subjects/CS506/lectures/L01.json  # silent preview, same timing logic
    python -m studio.render <json> --frames-only                          # only the slide PNGs (fast QA)
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

from studio import slides as S
from studio import voice as V

ROOT = Path(__file__).resolve().parent.parent


def load_config():
    p = ROOT / "config.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def as_list(x):
    if x is None:
        return []
    return x if isinstance(x, list) else [x]


def lecture_name(lec):
    """CS506-L05 for normal lectures, CS506-MID / CS506-FINAL for prep videos."""
    n = lec["lecture"]
    if isinstance(n, int) or str(n).isdigit():
        return f"{lec['subject']}-L{int(n):02d}"
    return f"{lec['subject']}-{str(n).upper()}"


def build_beats(lec):
    """A beat = one image shown while one piece of narration plays."""
    beats = []
    for si, s in enumerate(lec["slides"]):
        t = s["type"]
        chap = s.get("chapter") or s.get("heading")
        first = len(beats)
        if t == "points":
            for i, p in enumerate(s["points"]):
                say = p.get("say", "") if isinstance(p, dict) else ""
                beats.append(dict(slide=si, draw=("points", i + 1, i), say=say))
            for extra in as_list(s.get("say_after")):
                beats.append(dict(slide=si, draw=("points", len(s["points"]), -1), say=extra))
        elif t == "flow":
            for i, st in enumerate(s["steps"]):
                say = st.get("say", "") if isinstance(st, dict) else ""
                beats.append(dict(slide=si, draw=("flow", i + 1, i), say=say))
            for extra in as_list(s.get("say_after")):
                beats.append(dict(slide=si, draw=("flow", len(s["steps"]), -1), say=extra))
        elif t == "code":
            steps = s.get("steps") or [{"say": s.get("say", "")}]
            for i, st in enumerate(steps):
                beats.append(dict(slide=si, draw=("code", i), say=st.get("say", "")))
        elif t == "mcq":
            beats.append(dict(slide=si, draw=("mcq", False), say=s["say"]))
            beats.append(dict(slide=si, draw=("mcq", False), say="", silent=float(s.get("think", 4))))
            beats.append(dict(slide=si, draw=("mcq", True), say=s["reveal_say"]))
            chap = chap or "Quick Quiz"
        elif t == "summary":
            says = as_list(s.get("say"))
            if len(says) == len(s["points"]):
                for i, sy in enumerate(says):
                    beats.append(dict(slide=si, draw=("summary", i + 1), say=sy))
            else:
                for sy in says or [""]:
                    beats.append(dict(slide=si, draw=("summary", len(s["points"])), say=sy))
            chap = chap or "Quick Revision"
        else:  # title, definition, compare, outro
            for sy in as_list(s.get("say")) or [""]:
                beats.append(dict(slide=si, draw=(t,), say=sy))
            if t == "definition":
                chap = s.get("chapter") or f"What is {s['term']}?"
        if beats and len(beats) > first:
            beats[first]["chapter"] = chap
    return beats


def draw(meta, lec, beat, progress):
    s = lec["slides"][beat["slide"]]
    kind = beat["draw"][0]
    a = beat["draw"][1:]
    if kind == "title":
        return S.slide_title(meta, s, progress)
    if kind == "points":
        return S.slide_points(meta, s, progress, a[0], a[1])
    if kind == "flow":
        return S.slide_flow(meta, s, progress, a[0], a[1])
    if kind == "code":
        return S.slide_code(meta, s, progress, a[0])
    if kind == "mcq":
        return S.slide_mcq(meta, s, progress, a[0])
    if kind == "summary":
        return S.slide_summary(meta, s, progress, a[0])
    if kind == "definition":
        return S.slide_definition(meta, s, progress)
    if kind == "compare":
        return S.slide_compare(meta, s, progress)
    if kind == "outro":
        return S.slide_outro(meta, s, progress)
    raise ValueError(f"unknown slide type {kind}")


def fmt_ts(sec):
    sec = int(sec)
    h, m, s = sec // 3600, (sec % 3600) // 60, sec % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def chapters(beats, starts, total):
    out = []
    for b, st in zip(beats, starts):
        if b.get("chapter"):
            if out and out[-1][1] == b["chapter"]:
                continue
            if out and st - out[-1][0] < 10:   # YouTube: each chapter >= 10 s
                continue
            out.append((st, b["chapter"]))
    if out:
        out[0] = (0, out[0][1])
    return out if len(out) >= 3 else []


def youtube_text(lec, meta, chaps, total):
    yt = lec.get("youtube", {})
    lines = [f"# YouTube text — {meta['subject']} Lecture {meta['lecture']}", ""]
    lines += ["## Title options (pick one)", ""]
    for t in yt.get("titles", []):
        lines += ["```", t, "```", ""]
    desc = yt.get("description", "").rstrip()
    if chaps:
        desc += "\n\nChapters:\n" + "\n".join(f"{fmt_ts(t)} {name}" for t, name in chaps)
    if yt.get("hashtags"):
        desc += "\n\n" + " ".join(yt["hashtags"])
    lines += ["## Description", "", "```", desc, "```", ""]
    lines += ["## Tags (comma separated)", "", "```", ", ".join(yt.get("tags", [])), "```", ""]
    lines += [f"Video length: {fmt_ts(total)}", ""]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lecture_json")
    ap.add_argument("--out", default=None)
    ap.add_argument("--frames-only", action="store_true")
    args = ap.parse_args()

    src = Path(args.lecture_json).resolve()
    lec = json.loads(src.read_text(encoding="utf-8"))
    cfg = load_config()
    meta = dict(subject=lec["subject"], lecture=lec["lecture"], channel=cfg.get("channel_name", ""))
    voice = lec.get("voice", cfg.get("voice", V.DEFAULT_VOICE))
    rate = lec.get("rate", cfg.get("rate", "-4%"))
    name = lecture_name(lec)
    out = Path(args.out) if args.out else src.parent.parent / "out"
    work = ROOT / ".work" / name
    if work.exists():
        shutil.rmtree(work)
    (work / "img").mkdir(parents=True)
    (work / "aud").mkdir(parents=True)
    out.mkdir(parents=True, exist_ok=True)

    beats = build_beats(lec)
    print(f"{name}: {len(beats)} beats", flush=True)

    if args.frames_only:
        for i, b in enumerate(beats):
            draw(meta, lec, b, i / max(1, len(beats) - 1)).save(work / "img" / f"{i:04d}.png")
        print("frames ->", work / "img")
        return

    # 1) narration
    durs = []
    for i, b in enumerate(beats):
        wav = work / "aud" / f"{i:04d}.wav"
        if b.get("silent"):
            d = V.silence(wav, b["silent"])
        elif not b["say"].strip():
            d = V.silence(wav, 1.2)
        else:
            d = V.synth(b["say"], wav, voice=voice, rate=rate)
        durs.append(d)
        if i % 10 == 0:
            print(f"  voice {i + 1}/{len(beats)}", flush=True)
    total = sum(durs)
    starts, acc = [], 0.0
    for d in durs:
        starts.append(acc)
        acc += d

    # 2) slides
    for i, b in enumerate(beats):
        draw(meta, lec, b, (starts[i] + durs[i]) / total).save(work / "img" / f"{i:04d}.png")

    # 3) audio track
    with open(work / "aud.txt", "w") as f:
        for i in range(len(beats)):
            f.write(f"file 'aud/{i:04d}.wav'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "aud.txt",
                    "-c", "copy", "voice.wav"], cwd=work, check=True)

    # 4) video
    with open(work / "img.txt", "w") as f:
        for i, d in enumerate(durs):
            f.write(f"file 'img/{i:04d}.png'\nduration {d:.3f}\n")
        f.write(f"file 'img/{len(durs) - 1:04d}.png'\n")
    mp4 = out / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "img.txt",
                    "-i", "voice.wav", "-vf", "fps=24,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
                    "-tune", "stillimage", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-af",
                    "loudnorm=I=-16:TP=-1.5:LRA=11", "-shortest", "-movflags", "+faststart", str(mp4.resolve())],
                   cwd=work, check=True)

    # 5) thumbnail + youtube text
    S.thumbnail(meta, lec.get("thumb_title") or lec["title"]).save(out / f"{name}-thumbnail.jpg", quality=92)
    chaps = chapters(beats, starts, total)
    (out / f"{name}-youtube.md").write_text(youtube_text(lec, meta, chaps, total), encoding="utf-8")
    print(f"done: {mp4}  ({fmt_ts(total)})")


if __name__ == "__main__":
    sys.exit(main())
