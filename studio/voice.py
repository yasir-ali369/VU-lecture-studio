"""Narration voice.

Default (owner's choice 2026-12-08): **Parler** — AI4Bharat Indic Parler-TTS (Apache-2.0, open source),
the same fluent voice as the Infinite Uplift channel. Narration is written in **Devanagari letters but with
Urdu/everyday vocabulary** (see docs/RULES.md). Speed 1.25x by default.
Fallback: "asad" = Microsoft edge-tts ur-PK-AsadNeural (Urdu letters).

Parler is slow on CPU, so GitHub Actions makes it in 8 parallel jobs (tools/narrate_shard.py) that fill
.cache/tts; the render job then finds every line in the cache. PREVIEW=1 makes silent audio instead
(the Claude sandbox cannot download the model or reach Microsoft).
"""
import hashlib
import os
import re
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache" / "tts"
SR = 24000

PARLER_MODEL = "ai4bharat/indic-parler-tts"
PARLER_CAPTION = ("Rohit speaks with a warm, confident and friendly voice, like a helpful teacher explaining "
                  "to students, at a moderate pace with clear pronunciation and natural expression. The recording "
                  "is very high quality, with the speaker's voice sounding clear and very close up, and no "
                  "background noise.")
PARLER_EQ = "bass=g=3:f=110:w=0.7"
# Owner rule 2026-12-14 (PERMANENT): the voice level must stay the SAME through the whole video.
# dynaudnorm (rides the gain up and down) was replaced: every sentence is first set to one fixed speech level
# (level_match, median RMS of the voiced parts), then only a gentle compressor + limiter.
TARGET_DB = -20.0          # median RMS of voiced 20 ms frames, dBFS
LEVEL = "acompressor=threshold=-24dB:ratio=2.5:attack=8:release=120:makeup=1,alimiter=limit=0.95"
EDGE_VOICE = "ur-PK-AsadNeural"

_P = {}


def preview_mode():
    return os.environ.get("PREVIEW") == "1"


def est_seconds(text, speed=1.25):
    # ~14 characters per second at normal teaching pace, divided by the speed-up
    return max(1.2, len(text) / 14.0 / speed)


_SYMBOLS = re.compile(r"[()\[\]{}\"'“”‘’/\\|*_~#<>=+^`]")


def speakable(text):
    """Owner rule 2026-12-14: the model must read the script fluently. Remove symbols it stumbles on
    (brackets, quotes, slashes ...), turn dashes/ellipses into a breath (comma), tidy spaces, end with ।"""
    t = _SYMBOLS.sub(" ", text)
    t = re.sub(r"\s*(?:\.{2,}|…|—|–|\s-\s)\s*", ", ", t)
    t = re.sub(r"\s*,\s*(,\s*)+", ", ", t)
    t = re.sub(r"\s+([,।?!])", r"\1", t)
    t = re.sub(r"\s{2,}", " ", t).strip(" ,")
    if t and t[-1] not in "।?!.":
        t += "।"
    return t


def split_sentences(text, max_len=190):
    """Parler gets worse on long inputs: speak sentence by sentence (joined with short gaps)."""
    parts = [p.strip() for p in re.split(r"(?<=[।\.\?\!؟۔])\s+", text.strip()) if p.strip()]
    out = []
    for p in parts:
        while len(p) > max_len:
            cut = p.rfind(",", 0, max_len)
            cut = cut if cut > 40 else p.rfind(" ", 0, max_len)
            out.append(p[:cut + 1].strip())
            p = p[cut + 1:].strip()
        if p:
            out.append(p)
    # very short sentences ("पहला सवाल।") come out garbled on their own: join them to the next one
    merged = []
    for p in out:
        if merged and len(merged[-1]) < 28 and len(merged[-1]) + len(p) <= max_len + 30:
            merged[-1] = merged[-1] + " " + p
        else:
            merged.append(p)
    return merged


def _run(args):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args], check=True)


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                        "default=nw=1:nk=1", str(path)], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def silence(out_wav, seconds):
    _run(["-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", f"{seconds:.3f}", str(out_wav)])
    return seconds


# ---------------- Parler ----------------
def _parler():
    if not _P:
        import torch
        from parler_tts import ParlerTTSForConditionalGeneration
        from transformers import AutoTokenizer
        torch.set_num_threads(os.cpu_count() or 4)
        m = ParlerTTSForConditionalGeneration.from_pretrained(PARLER_MODEL)
        _P.update(m=m, pt=AutoTokenizer.from_pretrained(PARLER_MODEL),
                  dt=AutoTokenizer.from_pretrained(m.config.text_encoder._name_or_path))
    return _P


def _parler_sentence(text, caption, out_wav, seed):
    import numpy as np
    import soundfile as sf
    import torch
    P = _parler()
    d = P["dt"](caption, return_tensors="pt")
    q = P["pt"](text, return_tensors="pt")
    torch.manual_seed(seed)
    with torch.no_grad():
        o = P["m"].generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                            prompt_input_ids=q.input_ids, prompt_attention_mask=q.attention_mask)
    sr = P["m"].config.sampling_rate
    a = trim(o.cpu().numpy().squeeze().astype(np.float32), sr)
    onset = onset_ratio(a, sr)
    a = level_match(a, sr)                       # every sentence at the same speech level
    sf.write(str(out_wav), a, sr)
    return len(a) / sr, onset


def _rms_frames(a, sr, win=0.02):
    import numpy as np
    n = max(1, int(win * sr))
    k = len(a) // n
    if k == 0:
        return np.array([float(np.sqrt(np.mean(a ** 2)) if len(a) else 0.0)])
    return np.sqrt(np.mean(a[:k * n].reshape(k, n) ** 2, axis=1))


def trim(a, sr):
    """Trim silence at both ends WITHOUT eating soft first sounds (स, फ़, ह ...): the old cut (|x| > 0.01,
    30 ms pre-roll) chopped quiet word starts, which made openings sound weak. RMS frames, a threshold relative
    to the speech level, 150 ms pre-roll and a 12 ms fade-in."""
    import numpy as np
    if not len(a):
        return a
    r = _rms_frames(a, sr)
    voiced = r[r > 0.02 * (r.max() + 1e-9)]
    thr = 0.04 * float(np.median(voiced)) if len(voiced) else 0.002
    idx = np.where(r > thr)[0]
    if len(idx):
        f = int(0.02 * sr)
        a = a[max(0, idx[0] * f - int(0.15 * sr)): min(len(a), (idx[-1] + 1) * f + int(0.12 * sr))]
    fade = min(len(a), int(0.012 * sr))
    a = a.copy()
    a[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
    return a


def speech_db(a, sr):
    """Speech level of a clip = median RMS (dBFS) of its voiced 20 ms frames (pauses ignored)."""
    import numpy as np
    r = _rms_frames(np.asarray(a, dtype=np.float32), sr)
    v = r[r > 0.1 * (r.max() + 1e-9)]
    if not len(v) or float(np.median(v)) <= 1e-6:
        return None
    return 20 * float(np.log10(np.median(v)))


def level_match(a, sr, target=TARGET_DB):
    """Scale a clip so its speech level is exactly `target` (one fixed loudness for every sentence/beat)."""
    import numpy as np
    db = speech_db(a, sr)
    if db is None:
        return a
    g = 10 ** ((target - db) / 20)
    out = np.asarray(a, dtype=np.float32) * g
    peak = float(np.abs(out).max()) if len(out) else 0.0
    if peak > 0.98:                               # never clip: soft-limit the rare peaks instead
        out = np.tanh(out / 0.98 * 1.2) * 0.98 / np.tanh(1.2)
    return out.astype(np.float32)


def level_match_wav(path):
    """Same, in place, on a 16-bit wav file (used on every beat before the beats are joined)."""
    import wave
    import numpy as np
    with wave.open(str(path)) as w:
        sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    if ch != 1:
        a = a.reshape(-1, ch).mean(axis=1)
    b = level_match(a, sr)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(b, -1, 1) * 32767).astype(np.int16).tobytes())


def onset_ratio(a, sr):
    """Loudness of the first ~0.35 s of speech compared with the rest. A weak / swallowed first word gives a
    low ratio (owner complaint 2026-12-14: 'start me weak, mispronounce')."""
    import numpy as np
    r = _rms_frames(a, sr)
    if len(r) < 20:
        return 1.0
    med = float(np.median(r[r > 0.1 * r.max()])) if (r > 0.1 * r.max()).any() else 0.0
    if med <= 0:
        return 1.0
    on = np.where(r > 0.06 * med)[0]
    if not len(on):
        return 0.0
    head = r[on[0]: on[0] + 18]                  # 18 x 20 ms = first 0.36 s of speech
    return float(np.mean(head)) / med


def _parler_ok(text, secs, onset=1.0):
    """Parler sometimes mumbles, stops early or runs on. Normal: ~9-20 chars per second (before speed-up).
    It also sometimes swallows the first word: then the opening is much quieter than the rest."""
    cps = len(text) / max(secs, 0.1)
    return 6.5 <= cps <= 26 and onset >= 0.45


def _badness(text, secs, onset):
    cps = len(text) / max(secs, 0.1)
    speed_off = max(0.0, 9 - cps) + max(0.0, cps - 20)
    return speed_off + 6 * max(0.0, 0.7 - onset)


def parler_line(text, caption, speed, mp3):
    """One narration piece -> mp3 (sentence by sentence, checked, retried with a new seed if garbled)."""
    tmp = Path(str(mp3) + ".parts")
    tmp.mkdir(exist_ok=True)
    files = []
    for i, sent in enumerate(split_sentences(speakable(text))):
        w = tmp / f"{i:03d}.wav"
        best = None                               # keep the best take, not just the last one
        for attempt in range(5):
            cand = tmp / f"{i:03d}.try{attempt}.wav"
            secs, onset = _parler_sentence(sent, caption, cand, seed=7 + attempt * 101)
            bad = _badness(sent, secs, onset)
            if best is None or bad < best[0]:
                best = (bad, cand)
            if _parler_ok(sent, secs, onset):
                break
            print(f"    retry ({len(sent) / max(secs, .1):.1f} chars/s, onset {onset:.2f}): {sent[:50]}", flush=True)
        best[1].replace(w)
        files.append(w)
    lst = tmp / "list.txt"
    gap = tmp / "gap.wav"
    _run(["-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", "0.22", str(gap)])
    norm = []
    for f in files:
        n = f.with_suffix(".n.wav")
        _run(["-i", str(f), "-ac", "1", "-ar", "44100", str(n)])
        norm += [n, gap]
    lst.write_text("".join(f"file '{p.name}'\n" for p in norm[:-1]))
    _run(["-f", "concat", "-safe", "0", "-i", str(lst), "-af", f"{PARLER_EQ},{LEVEL},atempo={speed}",
          "-b:a", "192k", str(mp3)])
    for p in tmp.iterdir():
        p.unlink()
    tmp.rmdir()


# ---------------- edge-tts (fallback) ----------------
def edge_line(text, voice, rate, mp3):
    import asyncio
    import edge_tts
    last = None
    for attempt in range(5):
        try:
            asyncio.run(edge_tts.Communicate(text, voice, rate=rate).save(str(mp3)))
            if mp3.exists() and mp3.stat().st_size > 1000:
                return
        except Exception as e:
            last = e
        time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"edge-tts failed: {text[:60]} ({last})")


# ---------------- public ----------------
def cache_path(text, cfg):
    v = cfg.get("voice", "parler")
    if v == "parler":
        key = f"parler|{cfg.get('caption', PARLER_CAPTION)}|{cfg.get('speed', 1.25)}|{PARLER_EQ}|{LEVEL}|{TARGET_DB}|v4|{text}"
    else:
        key = f"edge|{cfg.get('edge_voice', EDGE_VOICE)}|{cfg.get('speed', 1.25)}|{text}"
    return CACHE / (hashlib.sha1(key.encode()).hexdigest()[:24] + ".mp3")


def make_mp3(text, cfg):
    """Make (or reuse) the cached mp3 for one narration piece. Returns its path."""
    CACHE.mkdir(parents=True, exist_ok=True)
    mp3 = cache_path(text, cfg)
    if mp3.exists() and mp3.stat().st_size > 1000:
        return mp3
    t0 = time.time()
    if cfg.get("voice", "parler") == "parler":
        parler_line(text, cfg.get("caption", PARLER_CAPTION), cfg.get("speed", 1.25), mp3)
    else:
        rate = f"{int(round((cfg.get('speed', 1.25) - 1) * 100)):+d}%"
        edge_line(text, cfg.get("edge_voice", EDGE_VOICE), rate, mp3)
    print(f"  voice {time.time() - t0:.0f}s: {text[:45]}", flush=True)
    return mp3


def synth(text, out_wav, cfg, pad=0.45):
    """Narration piece -> mono wav with `pad` s of silence after it. Returns duration."""
    if preview_mode():
        return silence(out_wav, est_seconds(text, cfg.get("speed", 1.25)) + pad)
    mp3 = make_mp3(text, cfg)
    _run(["-i", str(mp3), "-ac", "1", "-ar", str(SR), "-af", f"apad=pad_dur={pad}", str(out_wav)])
    level_match_wav(out_wav)                     # every beat at the same speech level too
    return duration(out_wav)
