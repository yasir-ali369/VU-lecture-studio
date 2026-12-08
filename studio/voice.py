"""Urdu narration.

Real voice: Microsoft neural voice via edge-tts (free). Runs on GitHub Actions (the Claude sandbox
cannot reach the Microsoft service). PREVIEW=1 makes silent audio of the estimated length instead,
so slides and timing can be checked anywhere.
"""
import asyncio
import hashlib
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache" / "tts"
DEFAULT_VOICE = "ur-PK-AsadNeural"   # male Pakistani Urdu (owner's choice)
SR = 24000


def preview_mode():
    return os.environ.get("PREVIEW") == "1"


def est_seconds(text):
    # ~13 characters per second for Urdu narration at a calm teaching pace
    return max(1.5, len(text) / 13.0)


async def _edge(text, voice, rate, pitch, path):
    import edge_tts
    comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
    await comm.save(str(path))


def synth(text, out_wav, voice=DEFAULT_VOICE, rate="-4%", pitch="+0Hz", pad=0.45):
    """Make out_wav (mono 24 kHz) with `pad` seconds of silence after the speech. Returns duration."""
    out_wav = Path(out_wav)
    if preview_mode():
        dur = est_seconds(text) + pad
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                        f"anullsrc=r={SR}:cl=mono", "-t", f"{dur:.3f}", str(out_wav)], check=True)
        return dur
    CACHE.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha1(f"{voice}|{rate}|{pitch}|{text}".encode()).hexdigest()[:20]
    mp3 = CACHE / f"{key}.mp3"
    if not mp3.exists() or mp3.stat().st_size < 1000:
        last = None
        for attempt in range(5):
            try:
                asyncio.run(_edge(text, voice, rate, pitch, mp3))
                if mp3.exists() and mp3.stat().st_size > 1000:
                    break
            except Exception as e:  # network hiccups: retry
                last = e
            import time
            time.sleep(3 * (attempt + 1))
        else:
            raise RuntimeError(f"TTS failed for: {text[:60]}... ({last})")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3), "-ac", "1", "-ar", str(SR),
                    "-af", f"apad=pad_dur={pad}", str(out_wav)], check=True)
    return duration(out_wav)


def silence(out_wav, seconds):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono",
                    "-t", f"{seconds:.3f}", str(out_wav)], check=True)
    return seconds


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                        "default=nw=1:nk=1", str(path)], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())
