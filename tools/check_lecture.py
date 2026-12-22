"""Script QA for a lecture JSON — runs BEFORE any voice is made (also in GitHub). Exit code 1 = must fix.

Usage:
    python tools/check_lecture.py subjects/CS506/lectures/L01.json [more.json ...]

Checks: structure, narration language (Devanagari letters, Urdu/everyday words, no bookish Hindi),
text lengths, MCQs, code compiles (java/python/c++/js), lecture coverage vs the handout text, length.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from studio.voice import est_seconds  # noqa: E402

TYPES = {"title", "points", "flow", "definition", "code", "compare", "mcq", "summary", "outro", "anim", "section"}

# Owner rule: modern everyday Urdu (written in Devanagari for the Parler voice). Bookish/Sanskrit Hindi
# words sound wrong to VU students -> use the Urdu/English word instead.
BOOKISH = {
    "अतः": "इसलिए", "तथा": "और", "किंतु": "लेकिन", "परंतु": "लेकिन", "उपरोक्त": "ऊपर वाला",
    "निम्नलिखित": "ये", "उदाहरणार्थ": "मिसाल के तौर पर", "अर्थात": "यानी", "हेतु": "के लिए",
    "द्वारा": "से / के ज़रिए", "सरल": "आसान", "आवश्यक": "ज़रूरी", "प्रयोग": "इस्तेमाल / यूज़",
    "विधि": "मेथड / तरीक़ा", "सूचना": "इनफ़ॉर्मेशन", "परिणाम": "रिज़ल्ट / नतीजा", "समस्या": "प्रॉब्लम / मसला",
    "उत्तर": "जवाब", "प्रश्न": "सवाल", "महत्वपूर्ण": "इम्पॉर्टेंट / अहम", "ज्ञान": "नॉलेज / इल्म",
    "भाषा": "लैंग्वेज / ज़बान", "विद्यार्थी": "स्टूडेंट्स", "धन्यवाद": "शुक्रिया", "नमस्ते": "हाय",
    "संगणक": "कंप्यूटर", "स्मृति": "मेमोरी", "कार्यक्रम": "प्रोग्राम", "आरंभ": "शुरू", "प्रारंभ": "शुरू",
    "समाप्त": "ख़त्म", "उपयोग": "इस्तेमाल / यूज़", "प्रकार": "टाइप / क़िस्म", "उद्देश्य": "मक़सद",
    "विशेष": "ख़ास", "केवल": "सिर्फ़", "सहायता": "मदद", "समय": "वक़्त", "कठिन": "मुश्किल", "शीघ्र": "जल्दी",
    "पश्चात": "बाद", "पूर्व": "पहले", "वर्णन": "बयान / समझाना", "संबंध": "ताल्लुक़ / रिलेशन",
    "अध्याय": "चैप्टर", "पाठ": "लेक्चर", "परीक्षा": "एग्ज़ाम", "शिक्षक": "टीचर", "विचार": "ख़याल / आइडिया",
    "स्पष्ट": "साफ़ / क्लियर", "निर्देश": "इंस्ट्रक्शन", "क्रम": "ऑर्डर / सीक्वेंस", "चरण": "स्टेप",
}
DEVANAGARI = re.compile(r"[ऀ-ॿ]")
ARABIC = re.compile(r"[؀-ۿ]")
LATIN = re.compile(r"[A-Za-z]")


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


def slide_text(s):
    parts = [s.get(k, "") for k in ("heading", "sub", "term", "meaning", "example", "question", "caption", "code")]
    for key in ("points", "steps"):
        for p in s.get(key, []) or []:
            parts += [p.get("text", ""), p.get("label", ""), p.get("detail", ""), p.get("sub", ""),
                      p.get("note", "")] if isinstance(p, dict) else [str(p)]
    for side in ("left", "right"):
        if side in s:
            parts += [s[side].get("title", "")] + s[side].get("items", [])
    parts += s.get("options", []) if isinstance(s.get("options"), list) else []
    return " ".join(x for x in parts if x).lower()


def check_code(s, where, errs, warns):
    lang = s.get("lang", "java").lower()
    code = s.get("code", "")
    if s.get("compile") is False:
        return
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        try:
            if lang == "java" and re.search(r"\bclass\s+\w+", code):
                if not shutil.which("javac"):
                    warns.append(f"{where}: javac not installed, code not compiled")
                    return
                m = re.search(r"public\s+(?:final\s+|abstract\s+)?class\s+(\w+)", code) or re.search(r"class\s+(\w+)", code)
                (td / f"{m.group(1)}.java").write_text(code)
                r = subprocess.run(["javac", "-d", str(td), str(td / f"{m.group(1)}.java")],
                                   capture_output=True, text=True, timeout=60)
                if r.returncode:
                    msg = (r.stderr.strip().splitlines() or ["?"])[0]
                    if "does not exist" in r.stderr or "cannot find symbol" in r.stderr:
                        warns.append(f"{where}: Java needs a library not installed here ({msg[:90]}) - check by eye")
                    else:
                        errs.append(f"{where}: Java does not compile: {msg[:120]} (set \"compile\": false only "
                                    f"for intentional fragments)")
            elif lang == "python":
                compile(code, "<slide>", "exec")
            elif lang in ("cpp", "c++", "c") and "main" in code and shutil.which("g++"):
                (td / "a.cpp").write_text(code)
                r = subprocess.run(["g++", "-fsyntax-only", str(td / "a.cpp")], capture_output=True, text=True)
                if r.returncode:
                    errs.append(f"{where}: C++ does not compile: {(r.stderr.splitlines() or ['?'])[0][:120]}")
            elif lang in ("js", "javascript") and shutil.which("node"):
                (td / "a.js").write_text(code)
                r = subprocess.run(["node", "--check", str(td / "a.js")], capture_output=True, text=True)
                if r.returncode:
                    errs.append(f"{where}: JavaScript syntax error: {(r.stderr.splitlines() or ['?'])[0][:120]}")
        except SyntaxError as e:
            errs.append(f"{where}: Python syntax error: {e}")


def final_rules(lec, errs):
    """Owner rules for FINAL TERM videos (2026-12-22, PERMANENT)."""
    import json as _j, re as _re
    from studio import slides as _S
    mcqs = [s for s in lec["slides"] if s["type"] == "mcq"]
    if len(mcqs) != 100:
        errs.append(f"FINAL must have exactly 100 MCQs (has {len(mcqs)})")
    if "caption" not in lec or "Aman" not in lec.get("caption", ""):
        errs.append("FINAL must use the Aman voice (set 'caption' with the Aman description)")
    th = lec.get("theme", "")
    if not th.startswith("f_") or th not in _S.FINAL_THEMES:
        errs.append(f"FINAL needs its own new theme f_<code> in slides.FINAL_THEMES (has '{th}')")
    else:
        mine = _S.FINAL_THEMES[th]
        used = {}
        for q in ROOT.glob("subjects/*/lectures/FINAL.json"):
            o = _j.loads(q.read_text(encoding="utf-8"))
            if o.get("subject") != lec.get("subject") and o.get("theme") == th:
                errs.append(f"theme {th} is already used by {o.get('subject')} FINAL")
        for k, v in _S.THEMES.items():
            if k == th:
                continue
            dist = sum(abs(a - b) for key in ("accent", "accent2", "bg_top") for a, b in zip(v[key], mine[key]))
            if dist < 120:
                errs.append(f"theme {th} colours are too close to theme '{k}' (distance {dist}) - pick new colours")
            if k in _S.FINAL_THEMES and (v["motif"], v["transition"], v["bullet"]) == (mine["motif"], mine["transition"], mine["bullet"]):
                errs.append(f"theme {th} has the same motif+transition+bullets as final theme '{k}'")
    nums = [s.get("total") for s in mcqs]
    if any(n != 100 for n in nums):
        errs.append("every FINAL MCQ needs total=100")
    lecs = [int(m.group(1)) for s in mcqs for m in [_re.search(r"Lecture (\d+)", s.get("handout", ""))] if m]
    if lecs and min(lecs) <= 18:
        errs.append("FINAL must not include midterm syllabus (lectures 1-18)")
    text = " ".join(str(s.get("say", "")) for s in lec["slides"] if s["type"] == "section")
    if text.count("सब्सक्राइब") < 2 or "लाइक" not in text:
        errs.append("FINAL needs subscribe at ~25% and ~50% and like at ~75% (section openings)")


def coverage(lec, path, warns):
    """Compare handout headings for this lecture with what the slides cover."""
    n = lec.get("lecture")
    if not (isinstance(n, int) or str(n).isdigit()):
        return
    from studio.render import unit_of
    pre = "W" if unit_of(lec) == "week" else "L"
    txt = ROOT / "subjects" / lec["subject"] / "text" / f"{pre}{int(n):02d}.txt"
    if not txt.exists():
        return
    all_text = " ".join(slide_text(s) for s in lec["slides"]) + " " + " ".join(
        " ".join(says(s)) for s in lec["slides"]).lower()
    stop = {"the", "and", "of", "to", "in", "a", "an", "for", "with", "on", "is", "are", "its", "using", "how", "what"}
    missing = []
    for line in txt.read_text(encoding="utf-8").splitlines():
        ln = line.strip()
        if not (4 <= len(ln) <= 60) or ln.endswith((".", ",", ";", ":")) or ln.lower().startswith(("lecture", "page")) \
                or ln.lower().strip() in ("reading material", "summary", "references", "course outline", "introduction",
                                          "example", "examples", "solution", "note", "objectives", "objective"):
            continue
        if not (re.match(r"^\d+(\.\d+)*\s+\S", ln) or (ln[:1].isupper() and len(ln.split()) <= 7
                                                      and sum(w[:1].isupper() for w in ln.split()) >= len(ln.split()) / 2)):
            continue
        words = [w for w in re.findall(r"[a-zA-Z]{3,}", ln.lower()) if w not in stop]
        if words and not any(w in all_text for w in words):
            missing.append(ln)
    for m in missing[:15]:
        warns.append(f"COVERAGE: handout heading not in slides: '{m}' (add it, or confirm it's not important)")


# English letter names as they are written in Devanagari narration (ए बी सी ...): a beat that OPENS with a spelled
# code ("सी पी यू ...") is where the voice model most often sounds weak or mispronounces (owner, 2026-12-14)
LETTER_NAMES = set("ए बी सी डी ई एफ़ एफ जी एच आई जे के एल एम एन ओ पी क्यू आर एस टी यू वी डब्ल्यू एक्स वाई ज़ेड ज़ी".split())


def check(path):
    errs, warns = [], []
    lec = json.loads(Path(path).read_text(encoding="utf-8"))
    for k in ("subject", "lecture", "title", "slides", "youtube"):
        if k not in lec:
            errs.append(f"missing '{k}'")
    voice = lec.get("voice", json.loads((ROOT / "config.json").read_text()).get("voice", "parler"))
    speed = lec.get("speed", 1.25)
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
            total += est_seconds(tx, speed) + 0.45
            if len(tx) > 600:
                warns.append(f"{where}: one narration piece is very long ({len(tx)} chars) - split it")
            if voice == "parler":
                if LATIN.search(tx):
                    errs.append(f"{where}: English letters in narration ('{LATIN.search(tx).group()}...'): write "
                                f"English words in Devanagari, e.g. जेवीएम, कम्पाइलर: {tx[:40]}")
                if ARABIC.search(tx):
                    errs.append(f"{where}: Urdu letters in narration - Parler needs Devanagari letters")
                if not DEVANAGARI.search(tx):
                    errs.append(f"{where}: narration is not in Devanagari: {tx[:40]}")
            for bad, good in BOOKISH.items():
                if re.search(rf"(?<![ऀ-ॿ]){re.escape(bad)}(?![ऀ-ॿ])", tx):
                    errs.append(f"{where}: bookish word '{bad}' -> use '{good}'")
            for bot in ("उर्दू में", "पूछ रहे हैं", "पूछ रहा है", "आसान अल्फ़ाज़ में", "दूसरे लफ़्ज़ों में", "ये वीडियो ऐसे",
                        "इस वीडियो में हम"):
                if bot in tx:
                    errs.append(f"{where}: bot-like phrase '{bot}' - owner rule: just say it, don't announce it")
            # owner rule 2026-12-14: a clear script so the voice model reads it fluently (see RULES "Clear for the voice")
            if re.search(r"[0-9०-९]", tx):
                warns.append(f"{where}: digits in narration - write numbers in words: {tx[:40]}")
            if re.search(r"[()\[\]{}\"“”/\\|*_#=+<>]", tx):
                warns.append(f"{where}: symbols in narration (brackets, quotes, slash ...) - the voice stumbles: {tx[:40]}")
            first = tx.strip().split()
            if len(first) >= 2 and all(w.strip(",।?!") in LETTER_NAMES for w in first[:2]):
                warns.append(f"{where}: narration starts with a spelled-out short code ('{' '.join(first[:3])}') - "
                             f"start with an easy word first (तो / अब / देखिए / ये ...): {tx[:40]}")
            for sent in re.split(r"(?<=[।?!])\s+", tx):
                if len(sent.split()) > 32:
                    warns.append(f"{where}: very long sentence ({len(sent.split())} words) - split it for a fluent voice: {sent[:40]}")
            if "ब्लैंक" in tx:
                errs.append(f"{where}: says 'blank' (ब्लैंक) - owner rule: never say blank, read the question naturally")
            if re.search(r"अस्सलाम|सलाम अलैकुम|السلام", tx):
                errs.append(f"{where}: no salam (owner rule) - the intro line is added automatically")
        if t == "mcq":
            if len(s.get("options", [])) != 4:
                warns.append(f"{where}: MCQ should have 4 options")
            if not (0 <= s.get("answer", -1) < len(s.get("options", []))):
                errs.append(f"{where}: answer index out of range")
            if not s.get("say") or not s.get("reveal_say"):
                errs.append(f"{where}: needs 'say' and 'reveal_say'")
            total += s.get("think", 3)
        if t == "code":
            n = len(s.get("code", "").rstrip("\n").split("\n"))
            if n > 22:
                warns.append(f"{where}: {n} code lines - more than ~22 gets too small, split the code")
            for st in s.get("steps", []):
                for a in st.get("lines", []):
                    nums = range(a[0], a[1] + 1) if isinstance(a, list) else [a]
                    if any(x < 1 or x > n for x in nums):
                        errs.append(f"{where}: highlight line {a} outside 1..{n}")
            check_code(s, where, errs, warns)
        if t == "anim":
            from studio.anims import PRESETS
            if s.get("preset") not in PRESETS:
                errs.append(f"{where}: unknown anim preset '{s.get('preset')}' (have: {', '.join(sorted(PRESETS))})")
            if not s.get("steps"):
                errs.append(f"{where}: anim needs 'steps' [{{say, stage}}]")
        if t == "points" and len(s.get("points", [])) > 6:
            warns.append(f"{where}: more than 6 points - split into two slides")
        for p in s.get("points", []) or []:
            if isinstance(p, dict) and len(p.get("text", "")) > 70:
                warns.append(f"{where}: point text too long for the screen: {p['text'][:40]}...")
    slides = lec.get("slides", [])
    if slides and slides[0].get("type") != "title":
        errs.append("first slide must be 'title'")
    if slides and slides[-1].get("type") != "outro":
        errs.append("last slide must be 'outro'")
    n_mcq = sum(s.get("type") == "mcq" for s in slides)
    if n_mcq < 2:
        warns.append(f"only {n_mcq} MCQ - every lecture should have 3-5")
    if not any(s.get("type") == "summary" for s in slides):
        warns.append("no Quick Revision (summary) slide")
    yt = lec.get("youtube", {})
    if len(yt.get("titles", [])) != 3:
        errs.append("youtube.titles must have exactly 3 options")
    for t in yt.get("titles", []):
        if len(t) > 100:
            errs.append(f"title over 100 chars: {t}")
    if not yt.get("description"):
        warns.append("youtube.description empty - write 1-2 lines on what this lecture explains")
    # owner rule 2026-12-14 (permanent): talk WITH the students in between, in every video
    talk = re.compile(r"आप |आपको|आपने|आपका|सोचिए|पेपर में|एग्ज़ाम|कमेंट|ध्यान से|याद रखिए|घबराइए|आप सोच")
    n_talk = sum(1 for s in slides for tx in says(s) if talk.search(tx))
    if n_talk < 4:
        warns.append(f"only {n_talk} narration pieces talk to the students - owner rule: talk with them in between "
                     f"(a question, a reassurance, an exam tip, a comment request), 4+ per video")
    # owner rule 2026-12-15 (permanent): fresh wording in every video — no stock lines reused from other videos
    sent = re.compile(r"[^।?!.]+[।?!.]")
    def _sents(l):
        out = set()
        for sl in l.get("slides", []):
            for tx in says(sl):
                for m in sent.findall(tx or ""):
                    m = re.sub(r"\s+", " ", m).strip()
                    if len(m.split()) >= 4:
                        out.add(m)
        return out
    mine = _sents(lec)
    seen = {}
    for other in ROOT.glob("subjects/*/lectures/*.json"):
        if other.resolve() == Path(path).resolve():
            continue
        try:
            for m in _sents(json.loads(other.read_text(encoding="utf-8"))) & mine:
                seen.setdefault(m, other.parent.parent.name + "/" + other.stem)
        except (ValueError, OSError):
            pass
    if len(seen) > 3:
        ex = "; ".join(f"'{m[:50]}' ({w})" for m, w in list(seen.items())[:4])
        warns.append(f"{len(seen)} narration sentences already used in other videos - owner rule: fresh wording "
                     f"in every video, e.g. {ex}")
    coverage(lec, path, warns)
    mins = total / 60
    final = str(lec.get("lecture", "")).upper() == "FINAL"
    cap = 60 if final else 30            # FINAL = 100 MCQs (owner rule 2026-12-22)
    if mins > cap:
        errs.append(f"estimated {mins:.1f} min - max is {cap} min, cut or split the video")
    if final:
        final_rules(lec, errs)
    return errs, warns, mins


def main():
    bad = False
    for p in sys.argv[1:]:
        errs, warns, mins = check(p)
        print(f"== {p}: ~{mins:.1f} min estimated (at 1.25x)")
        for e in errs:
            print("  ERROR:", e)
        for w in warns:
            print("  warn: ", w)
        if not errs:
            print("  OK - no errors")
        bad |= bool(errs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
