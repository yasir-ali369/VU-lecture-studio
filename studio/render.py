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

from PIL import Image

from studio import humanize as HUM
from studio import slides as S
from studio import voice as V

ROOT = Path(__file__).resolve().parent.parent
FPS = 24
ANIMATED = ("anim", "mcqp")    # beat kinds that move (mcqp answer beats are still)
ANIM_MAX_SEC = 9          # an animation plays over at most this many seconds of its narration, then holds
NUM_WORDS = ("शून्य एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस "
             "इक्कीस बाईस तेईस चौबीस पच्चीस छब्बीस सत्ताईस अट्ठाईस उनतीस तीस इकतीस बत्तीस तैंतीस चौंतीस "
             "पैंतीस छत्तीस सैंतीस अड़तीस उनतालीस चालीस इकतालीस बयालीस तैंतालीस चवालीस पैंतालीस छियालीस "
             "सैंतालीस अड़तालीस उनचास पचास").split()
SKIP_IN_TOPICS = {"introduction", "quick quiz", "quick revision", "thanks for watching!", "mcqs", "wrap-up"}


def load_config():
    p = ROOT / "config.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def as_list(x):
    if x is None:
        return []
    return x if isinstance(x, list) else [x]


def is_num(n):
    return isinstance(n, int) or str(n).isdigit()


def unit_of(lec):
    """'lecture' (default) or 'week' (subjects whose handout is divided week by week, e.g. CS621)."""
    if lec.get("unit"):
        return lec["unit"]
    p = ROOT / "subjects" / lec["subject"] / "subject.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8")).get("unit", "lecture")
    return "lecture"


def lecture_name(lec):
    """CS506-L05 for lectures, CS621-W01 for week-wise subjects, CS506-MID / CS506-FINAL for prep videos."""
    n = lec["lecture"]
    pre = "W" if unit_of(lec) == "week" else "L"
    return f"{lec['subject']}-{pre}{int(n):02d}" if is_num(n) else f"{lec['subject']}-{str(n).upper()}"


# ---------------- subject info + theme ----------------
def subject_file(lec):
    return ROOT / "subjects" / lec["subject"] / "subject.json"


def load_subject(lec, write_theme=True):
    """subject.json; gives the subject its own theme (first unused) and saves it."""
    p = subject_file(lec)
    sub = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"code": lec["subject"]}
    if not sub.get("theme"):
        used = set()
        for q in (ROOT / "subjects").glob("*/subject.json"):
            if q != p:
                used.add(json.loads(q.read_text(encoding="utf-8")).get("theme"))
        free = [t for t in S.THEME_ORDER if t not in used] or S.THEME_ORDER
        sub["theme"] = free[0]
        if write_theme:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(sub, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return sub


# Opening lines (owner rules 2026-12-14/15): a full, easy sentence for the voice; varied per video (fresh wording);
# NEVER call a MID/FINAL prep video a "topic" — it is preparation, so prep videos have their own lines.
GREET_LECTURE = ["हाय स्टूडेंट्स, कैसे हैं आप सब? उम्मीद है पढ़ाई अच्छी चल रही है।",
                 "हाय स्टूडेंट्स, उम्मीद है आप सब ठीक होंगे।",
                 "हाय स्टूडेंट्स, कैसे हैं आप? आज का टॉपिक एग्ज़ाम के लिए भी काफ़ी इम्पॉर्टेंट है।",
                 "हाय स्टूडेंट्स, चाय का कप साथ रख लीजिए, आज एक मज़ेदार लेक्चर है।",
                 "हाय स्टूडेंट्स, उम्मीद है आप सब ख़ैरियत से होंगे और पढ़ाई का मूड बना हुआ है।"]
GREET_PREP = ["हाय स्टूडेंट्स, कैसे हैं आप सब? पेपर क़रीब है, तो आज मिल कर पक्की तैयारी करते हैं।",
              "हाय स्टूडेंट्स, उम्मीद है आप सब ठीक होंगे। एग्ज़ाम से पहले ये वीडियो आपकी रिवीज़न आसान कर देगी।",
              "हाय स्टूडेंट्स, कॉपी और पेन साथ रख लीजिए, आज सवालों की बारी है।",
              "हाय स्टूडेंट्स, पेपर की टेंशन एक तरफ़ रखिए, आज सब कुछ एक जगह दोहरा लेते हैं।",
              "हाय स्टूडेंट्स, उम्मीद है तैयारी अच्छी चल रही है, आज उसे और मज़बूत करते हैं।"]
PREP_LINE = ["आज हम {code}, यानी {name}, के {what} की पूरी तैयारी करेंगे।",
             "आज {code}, यानी {name}, के {what} के अहम सवाल एक एक कर के हल करेंगे।",
             "इस वीडियो में {code}, यानी {name}, के {what} की तैयारी शुरू से आख़िर तक होगी।"]
GREET = GREET_LECTURE   # kept for old imports


def intro_text(lec, sub):
    """Owner rule: every video starts with 'Hi students, aaj hum <code> <name> ka lecture number N dekhenge'.
    2026-12-14: the opening must be clear for the voice model — a lone short 'हाय स्टूडेंट्स!' came out weak or
    mispronounced, so the greeting is a full, easy sentence (varied per video) before the subject code."""
    code = sub.get("spoken_code") or lec["subject"]
    name = sub.get("spoken_name") or sub.get("name", "")
    n = lec["lecture"]
    key = f"{lec.get('subject')}-{n}"
    h = sum(ord(c) * (i + 1) for i, c in enumerate(key))
    if is_num(n):
        hi = GREET_LECTURE[h % len(GREET_LECTURE)]
        num = NUM_WORDS[int(n)] if int(n) < len(NUM_WORDS) else str(n)
        if unit_of(lec) == "week":
            return f"{hi} आज हम {code}, यानी {name}, का वीक नंबर {num} पढ़ेंगे।"
        return f"{hi} आज हम {code}, यानी {name}, का लेक्चर नंबर {num} देखेंगे।"
    what = {"MID": "मिडटर्म", "FINAL": "फ़ाइनल टर्म"}.get(str(n).upper(), str(n))
    hi = GREET_PREP[h % len(GREET_PREP)]
    line = PREP_LINE[(h // 7) % len(PREP_LINE)].format(code=code, name=name, what=what)
    return f"{hi} {line}"


# ---------------- beats ----------------
def build_beats(lec, sub=None):
    """A beat = one image shown while one piece of narration plays."""
    beats = []
    if sub is not None and lec.get("auto_intro", True):
        beats.append(dict(slide=0, draw=("title",), say=intro_text(lec, sub), chapter="Introduction"))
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
        elif t == "anim":
            for i, st in enumerate(s["steps"]):
                beats.append(dict(slide=si, draw=("anim", st.get("stage", i)), say=st.get("say", "")))
        elif t == "code":
            steps = s.get("steps") or [{"say": s.get("say", "")}]
            for i, st in enumerate(steps):
                beats.append(dict(slide=si, draw=("code", i), say=st.get("say", "")))
        elif t == "mcq" and s.get("n"):          # exam-prep MCQ: animated options, countdown, WHY box
            beats.append(dict(slide=si, draw=("mcqp", "q"), say=s["say"]))
            if s.get("think"):                    # owner: prep videos teach, no guessing timer by default
                beats.append(dict(slide=si, draw=("mcqp", "think"), say="", silent=float(s["think"])))
            beats.append(dict(slide=si, draw=("mcqp", "a"), say=s["reveal_say"]))
        elif t == "section":
            beats.append(dict(slide=si, draw=("section",), say=s.get("say", "")))
        elif t == "mcq":
            beats.append(dict(slide=si, draw=("mcq", False), say=s["say"]))
            beats.append(dict(slide=si, draw=("mcq", False), say="", silent=float(s.get("think", 3))))
            beats.append(dict(slide=si, draw=("mcq", True), say=s["reveal_say"]))
            chap = s.get("chapter") or "Quick Quiz"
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
            if t == "title":
                chap = None if sub is not None else (s.get("chapter") or "Introduction")
            if t == "outro":
                chap = "Wrap-up"
        if len(beats) > first and chap:
            beats[first]["chapter"] = chap
    for b in beats:                      # owner rule: common words in English (studio/humanize.py)
        b["say"] = HUM.english_words(b["say"])
    if sub is not None:                  # owner rule: subscribe in the middle AND at the end of every video
        HUM.ensure_subscribe(beats, f"{lec.get('subject')}-{lec.get('lecture')}")
    return beats


def draw(meta, lec, beat, progress, t=1.0):
    """t = animation time 0..1 inside the beat (only 'anim' slides move; t=1 is the finished picture)."""
    s = lec["slides"][beat["slide"]]
    kind, a = beat["draw"][0], beat["draw"][1:]
    meta = dict(meta, handout=s.get("handout"))
    if kind == "anim":
        return S.slide_anim(meta, s, progress, a[0], t)
    if kind == "mcqp":
        return S.slide_mcq_prep(meta, s, progress, a[0], t)
    if kind == "section":
        return S.slide_section(meta, s, progress)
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


# ---------------- transitions (animation) ----------------
def ease(t):
    return t * t * (3 - 2 * t)


def transition_frame(a, b, t, style):
    t = ease(t)
    if style == "slide":
        img = Image.new("RGB", a.size)
        off = int(t * a.width)
        img.paste(a, (-off, 0))
        img.paste(b, (a.width - off, 0))
        return img
    if style == "up":
        img = Image.new("RGB", a.size)
        off = int(t * a.height)
        img.paste(a, (0, -off))
        img.paste(b, (0, a.height - off))
        return img
    if style == "zoom":
        sc = 0.9 + 0.1 * t
        w, h = int(b.width * sc), int(b.height * sc)
        canvas = a.copy()
        canvas.paste(b.resize((w, h)), ((a.width - w) // 2, (a.height - h) // 2))
        return Image.blend(a, canvas, t)
    if style == "wipe":
        img = a.copy()
        x = int(t * a.width)
        if x > 0:
            img.paste(b.crop((0, 0, x, a.height)), (0, 0))
        return img
    if style == "iris":            # circle opens from the centre (final-term themes)
        from PIL import ImageDraw as _D
        m = Image.new("L", a.size, 0)
        r = t * (a.width ** 2 + a.height ** 2) ** 0.5 / 2
        cx, cy = a.width / 2, a.height / 2
        _D.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
        return Image.composite(b, a, m)
    if style == "blinds":          # vertical blinds turn (final-term themes)
        img = a.copy()
        n, bw = 12, a.width / 12
        for k in range(n):
            w = int(bw * t + 0.999)
            if w > 0:
                x = int(k * bw)
                img.paste(b.crop((x, 0, x + w, a.height)), (x, 0))
        return img
    return Image.blend(a, b, t)   # fade


def fmt_ts(sec):
    sec = int(sec)
    h, m, s = sec // 3600, (sec % 3600) // 60, sec % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def chapters(beats, starts):
    out = []
    for b, st in zip(beats, starts):
        if b.get("chapter"):
            if out and out[-1][1] == b["chapter"]:
                continue
            while out and st - out[-1][0] < 10:   # YouTube: each chapter >= 10 s -> drop the short one
                out.pop()
            out.append((st, b["chapter"]))
    if out:
        out[0] = (0, out[0][1])
    return out if len(out) >= 3 else []


def youtube_text(lec, sub, chaps, total, cfg):
    """Owner rules: say which subject + lecture, what is explained (chapter-wise), fixed hashtags."""
    yt = lec.get("youtube", {})
    code, name = lec["subject"], sub.get("name", "")
    n = lec["lecture"]
    which = f"{'Week' if unit_of(lec) == 'week' else 'Lecture'} {int(n)}" if is_num(n) else {"MID": "Midterm Preparation", "FINAL": "Final Term Preparation"}.get(
        str(n).upper(), str(n))
    topics = [c for _, c in chaps if c.lower() not in SKIP_IN_TOPICS] or [lec["title"]]
    desc = [f"{code} {name} | {which} in Urdu | Virtual University of Pakistan (VU)", ""]
    if yt.get("description"):
        desc += [yt["description"].strip(), ""]
    desc += [f"What this video explains ({code} {which}):"]
    desc += [f"- {t}" for t in topics]
    desc += ["", "Short, easy Urdu explanations of VU lectures with examples, code and MCQs for midterm and "
             "final term preparation. Subscribe to VU HUB and share with your VU class group."]
    if chaps:
        desc += ["", "Chapters:"] + [f"{fmt_ts(t)} {c}" for t, c in chaps]
    hs = []
    for h in cfg.get("hashtags", ["#VirtualUniversity", "#VUShortLectures"]) + [f"#{code}"] + yt.get("hashtags", []):
        if h.lower() not in [x.lower() for x in hs]:
            hs.append(h)
    desc += ["", " ".join(hs[:6])]
    base = [code.lower(), f"{code.lower()} {which.lower()}", f"{code.lower()} urdu", f"{code.lower()} short lectures",
            f"vu {code.lower()}", f"virtual university {code.lower()}", "vu short lectures", "vu lectures in urdu"]
    tags = []
    for t in base + yt.get("tags", []):
        if t.lower() not in tags:
            tags.append(t.lower())
    while len(", ".join(tags)) > 480:
        tags.pop()
    lines = [f"# YouTube text — {lecture_name(lec)}", "", "## Title options (pick one)", ""]
    for t in yt.get("titles", []):
        lines += ["```", t, "```", ""]
    lines += ["## Description", "", "```", "\n".join(desc), "```", "", "## Tags", "", "```", ", ".join(tags), "```",
              "", f"Video length: {fmt_ts(total)}", ""]
    return "\n".join(lines)


def loudnorm_linear(wav):
    """Two-pass loudnorm: pass 1 measures, pass 2 applies one constant gain (linear=true) -> no pumping."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(wav), "-af",
                        "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    try:
        m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
        return ("loudnorm=I=-16:TP=-1.5:LRA=11:linear=true:"
                f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
                f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}")
    except (ValueError, KeyError):
        return "loudnorm=I=-16:TP=-1.5:LRA=11"


def loudness_qa(wav, starts, durs, beats):
    """VIDEO QA (owner rule 2026-12-14): the voice must not go soft and come back. Checks the speech level of
    every beat and of every ~2 s stretch of speech against the median of the whole video."""
    import wave
    import numpy as np
    with wave.open(str(wav)) as w:
        sr = w.getframerate()
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    n = int(0.02 * sr)
    k = len(a) // n
    r = np.sqrt(np.mean(a[:k * n].reshape(k, n) ** 2, axis=1)) + 1e-9
    voiced = r > 0.1 * np.percentile(r, 99)
    med = float(np.median(r[voiced]))
    out = []
    lv = []
    for i, (st, d) in enumerate(zip(starts, durs)):
        seg = slice(int(st / 0.02), int((st + d) / 0.02))
        v = r[seg][voiced[seg]]
        if len(v) < 25 or beats[i].get("silent"):
            continue
        db = 20 * np.log10(np.median(v) / med)
        lv.append(db)
        if abs(db) > 3:
            out.append(f"beat {i}: voice level {db:+.1f} dB vs the rest (should be within 3 dB): "
                       f"{beats[i]['say'][:40]}")
    win = 100                                     # 100 x 20 ms = 2 s
    for j in range(0, k - win, win // 2):
        v = r[j:j + win][voiced[j:j + win]]
        if len(v) > 50:
            db = 20 * np.log10(np.median(v) / med)
            if db < -6:
                out.append(f"at {fmt_ts(j * 0.02)}: voice drops {db:.1f} dB for ~2 s")
    if lv:
        print(f"voice level per beat: spread {min(lv):+.1f} .. {max(lv):+.1f} dB (target within ±3)")
    return out


def voice_cfg(lec, cfg):
    v = dict(voice=cfg.get("voice", "parler"), speed=cfg.get("speed", 1.25))
    for k in ("voice", "speed", "caption"):
        if k in lec:
            v[k] = lec[k]
    return v


def prepare(path):
    """Load lecture + subject + voice settings (also used by tools/narrate_shard.py)."""
    lec = json.loads(Path(path).read_text(encoding="utf-8"))
    cfg = load_config()
    sub = load_subject(lec)
    return lec, cfg, sub, voice_cfg(lec, cfg), build_beats(lec, sub)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lecture_json")
    ap.add_argument("--out", default=None)
    ap.add_argument("--frames-only", action="store_true")
    args = ap.parse_args()

    src = Path(args.lecture_json).resolve()
    lec, cfg, sub, vcfg, beats = prepare(src)
    S.set_theme(lec.get("theme") or sub["theme"])
    meta = dict(subject=lec["subject"], lecture=lec["lecture"], channel=cfg.get("channel_name", ""),
                unit=unit_of(lec))
    name = lecture_name(lec)
    out = Path(args.out) if args.out else src.parent.parent / "out"
    work = ROOT / ".work" / name
    if work.exists():
        shutil.rmtree(work)
    (work / "img").mkdir(parents=True)
    (work / "aud").mkdir(parents=True)
    out.mkdir(parents=True, exist_ok=True)
    print(f"{name}: {len(beats)} beats, theme {S.T['name']}, voice {vcfg}", flush=True)

    if args.frames_only:
        for i, b in enumerate(beats):
            draw(meta, lec, b, i / max(1, len(beats) - 1)).save(work / "img" / f"{i:04d}.png")
            if b["draw"][0] in ANIMATED and b["draw"][1] != "a":   # also in-between animation frames to check
                for tt in (0.15, 0.4, 0.7):
                    draw(meta, lec, b, i / max(1, len(beats) - 1), tt).save(
                        work / "img" / f"{i:04d}-anim{int(tt * 100):02d}.png")
        print("frames ->", work / "img")
        return

    # 1) narration
    durs, problems = [], []
    for i, b in enumerate(beats):
        wav = work / "aud" / f"{i:04d}.wav"
        if b.get("silent"):
            d = V.silence(wav, b["silent"])
        elif not b["say"].strip():
            d = V.silence(wav, 1.0)
        else:
            d = V.synth(b["say"], wav, vcfg)
            speech, exp = d - 0.45, V.est_seconds(b["say"], vcfg["speed"])
            if not V.preview_mode() and (speech < 0.4 * exp or speech > 2.6 * exp):
                problems.append(f"beat {i}: {speech:.1f}s spoken vs ~{exp:.1f}s expected: {b['say'][:50]}")
        durs.append(d)
    total = sum(durs)
    starts, acc = [], 0.0
    for d in durs:
        starts.append(acc)
        acc += d

    # 2) slides + transitions (0.2 s fade when a point appears, theme transition 0.4 s between slides)
    imgs = [draw(meta, lec, b, (starts[i] + durs[i]) / total) for i, b in enumerate(beats)]
    # every image gets a whole number of frames, placed on the audio timeline (no drift)
    entries, k, cur = [], 0, 0

    import os
    (work / "seq").mkdir()

    def put(im, end_time):
        """Save the image once, then hard-link it once per video frame (exact constant frame rate)."""
        nonlocal k, cur
        frames = max(1, round(end_time * FPS) - cur)
        p = work / f"img/{k:05d}.png"
        im.save(p, compress_level=1)
        for _ in range(frames):
            os.link(p, work / "seq" / f"{cur:06d}.png")
            cur += 1
        entries.append((p.name, frames / FPS))
        k += 1

    def put_anim(i, end_time):
        """Animated beat: the picture moves during the first part of the narration, then holds."""
        nonlocal k, cur
        frames = max(1, round(end_time * FPS) - cur)
        if beats[i]["draw"][0] == "mcqp":      # options appear in step with the whole question narration
            anim_frames = max(1, int(frames * 0.9))
        else:
            anim_frames = max(1, min(frames, ANIM_MAX_SEC * FPS, int(frames * 0.85)))
        prog = (starts[i] + durs[i]) / total
        last_p = None
        for f in range(frames):
            if f % 2 == 0 and f <= anim_frames + 1:     # a new picture every 2 frames (12 per second)
                tt = min(1.0, f / anim_frames)
                p = work / f"img/{k:05d}.png"
                draw(meta, lec, beats[i], prog, tt).save(p, compress_level=1)
                entries.append((p.name, 2 / FPS))
                k += 1
                last_p = p
            os.link(last_p, work / "seq" / f"{cur:06d}.png")
            cur += 1

    style = S.T.get("transition", "fade")
    for i, im in enumerate(imgs):
        end = starts[i] + durs[i]
        n_tr = 0
        if i + 1 < len(imgs):
            n_tr = 5 if beats[i + 1]["slide"] == beats[i]["slide"] else 10
        if beats[i]["draw"][0] in ANIMATED and beats[i]["draw"][1] != "a":
            put_anim(i, end - n_tr / FPS)
        else:
            put(im, end - n_tr / FPS)
        for f in range(1, n_tr + 1):
            st = "fade" if beats[i + 1]["slide"] == beats[i]["slide"] else style
            put(transition_frame(im, imgs[i + 1], f / (n_tr + 1), st), end - (n_tr - f) / FPS)
    last = work / "seq" / f"{cur - 1:06d}.png"     # pad so video >= audio; -shortest trims to the audio
    while cur < round(total * FPS) + FPS:
        os.link(last, work / "seq" / f"{cur:06d}.png")
        cur += 1

    # 3) audio track
    with open(work / "aud.txt", "w") as f:
        for i in range(len(beats)):
            f.write(f"file 'aud/{i:04d}.wav'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "aud.txt",
                    "-c", "copy", "voice.wav"], cwd=work, check=True)
    # owner rule 2026-12-14: one steady voice level. Single-pass loudnorm rides the gain up and down (that made
    # the voice go soft and come back), so: measure once, then ONE fixed gain for the whole file (linear).
    af = loudnorm_linear(work / "voice.wav")
    if not V.preview_mode():
        problems += loudness_qa(work / "voice.wav", starts, durs, beats)

    # 4) video
    mp4 = out / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", "seq/%06d.png",
                    "-i", "voice.wav", "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-crf", "20",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-af", af,
                    "-shortest", "-movflags", "+faststart", str(mp4.resolve())], cwd=work, check=True)

    # 5) thumbnail + youtube text + QA report
    (S.thumbnail_final(meta, sub.get("name", ""), lec.get("prep_range", ""), lec.get("mcq_count", 100))
     if str(lec["lecture"]).upper() == "FINAL" else
     S.thumbnail_prep(meta, sub.get("name", ""), lec.get("prep_range", ""), lec.get("mcq_count", 50))
     if not is_num(lec["lecture"]) else
     S.thumbnail(meta, lec.get("thumb_title") or lec["title"], sub.get("name", ""))).save(
        out / f"{name}-thumbnail.jpg", quality=95)
    chaps = chapters(beats, starts)
    (out / f"{name}-youtube.md").write_text(youtube_text(lec, sub, chaps, total, cfg), encoding="utf-8")
    real = V.duration(mp4)
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "csv=p=0",
                        str(mp4)], capture_output=True, text=True).stdout.split()
    lens = {x.split(",")[0]: float(x.split(",")[1]) for x in r if "," in x}
    if abs(lens.get("video", 0) - lens.get("audio", 0)) > 0.5 or abs(real - total) > 1:
        problems.append(f"video {lens.get('video')}s / audio {lens.get('audio')}s / expected {total:.1f}s")
    bd = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(mp4), "-vf", "blackdetect=d=0.5:pix_th=0.08",
                         "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    for ln in bd.splitlines():
        if "black_start" in ln:
            problems.append("black frames in the video: " + ln.split("]")[-1].strip())
    cap = 60 if str(lec.get("lecture", "")).upper() == "FINAL" else 30   # FINAL = 100 MCQs (owner 2026-12-22)
    if total > cap * 60:
        problems.append(f"longer than {cap} minutes")
    print("===== VIDEO QA =====")
    print(f"length {fmt_ts(real)}, beats {len(beats)}, theme {S.T['name']}, problems {len(problems)}")
    for p in problems:
        print("PROBLEM:", p)
    print("===== END QA =====")
    (out / f"{name}-qa.txt").write_text("\n".join(problems) or "OK", encoding="utf-8")
    print(f"done: {mp4}  ({fmt_ts(real)})")


if __name__ == "__main__":
    sys.exit(main())
