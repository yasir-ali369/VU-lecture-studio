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
EDGE_VOICE = "ur-PK-AsadNeural"

_P = {}


def preview_mode():
    return os.environ.get("PREVIEW") == "1"


def est_seconds(text, speed=1.25):
    # ~14 characters per second at normal teaching pace, divided by the speed-up
    return max(1.2, len(text) / 14.0 / speed)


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
    a = o.cpu().numpy().squeeze().astype(np.float32)
    nz = np.where(np.abs(a) > 0.01)[0]          # trim silence at both ends
    if len(nz):
        sr = P["m"].config.sampling_rate
        a = a[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.08 * sr)]
    sf.write(str(out_wav), a, P["m"].config.sampling_rate)
    return len(a) / P["m"].config.sampling_rate


def _parler_ok(text, secs):
    """Parler sometimes mumbles, stops early or runs on. Normal: ~9-20 chars per second (before speed-up)."""
    cps = len(text) / max(secs, 0.1)
    return 6.5 <= cps <= 26


def parler_line(text, caption, speed, mp3):
    """One narration piece -> mp3 (sentence by sentence, checked, retried with a new seed if garbled)."""
    tmp = Path(str(mp3) + ".parts")
    tmp.mkdir(exist_ok=True)
    files = []
    for i, sent in enumerate(split_sentences(text)):
        w = tmp / f"{i:03d}.wav"
        for attempt in range(4):
            secs = _parler_sentence(sent, caption, w, seed=7 + attempt * 101)
            if _parler_ok(sent, secs):
                break
            print(f"    retry (garbled? {len(sent) / max(secs, .1):.1f} chars/s): {sent[:50]}", flush=True)
        files.append(w)
    lst = tmp / "list.txt"
    gap = tmp / "gap.wav"
    _run(["-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", "0.18", str(gap)])
    norm = []
    for f in files:
        n = f.with_suffix(".n.wav")
        _run(["-i", str(f), "-ac", "1", "-ar", "44100", str(n)])
        norm += [n, gap]
    lst.write_text("".join(f"file '{p.name}'\n" for p in norm[:-1]))
    _run(["-f", "concat", "-safe", "0", "-i", str(lst), "-af", f"{PARLER_EQ},atempo={speed}",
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
        key = f"parler|{cfg.get('caption', PARLER_CAPTION)}|{cfg.get('speed', 1.25)}|{PARLER_EQ}|v2|{text}"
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
    return duration(out_wav)
