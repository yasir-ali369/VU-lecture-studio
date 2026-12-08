"""Make short voice samples (run by .github/workflows/voice-test.yml).

Variants: speaking speed, and how English technical words are written in the script
(Latin letters vs Urdu letters), so the owner can hear which sounds more natural.
"""
import asyncio
import os
import sys
from pathlib import Path

import edge_tts

LATIN = ("السلام علیکم دوستو! آج ہم سمجھیں گے کہ Java program چلتا کیسے ہے۔ "
         "پہلے compiler آپ کے code کو bytecode میں بدلتا ہے، پھر JVM اسے run کرتی ہے۔ "
         "اسی لیے Java کو platform independent کہتے ہیں۔")
URDU_LETTERS = ("السلام علیکم دوستو! آج ہم سمجھیں گے کہ جاوا پروگرام چلتا کیسے ہے۔ "
                "پہلے کمپائلر آپ کے کوڈ کو بائٹ کوڈ میں بدلتا ہے، پھر جے وی ایم اسے رن کرتی ہے۔ "
                "اسی لیے جاوا کو پلیٹ فارم انڈیپینڈنٹ کہتے ہیں۔")

VARIANTS = [
    ("1-asad-normal-english-letters", "ur-PK-AsadNeural", "-4%", LATIN),
    ("2-asad-normal-urdu-letters", "ur-PK-AsadNeural", "-4%", URDU_LETTERS),
    ("3-asad-faster", "ur-PK-AsadNeural", "+6%", LATIN),
    ("4-asad-slower", "ur-PK-AsadNeural", "-12%", LATIN),
    ("5-salman-india-urdu-male", "ur-IN-SalmanNeural", "-4%", LATIN),
]


async def make(out, name, voice, rate, text):
    await edge_tts.Communicate(text, voice, rate=rate).save(str(out / f"{name}.mp3"))


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "samples")
    out.mkdir(exist_ok=True)
    custom = (os.environ.get("TEXT") or "").strip()
    for name, voice, rate, text in VARIANTS:
        asyncio.run(make(out, name, voice, rate, custom or text))
        print("made", name)


if __name__ == "__main__":
    main()
