"""Voice samples for the owner to compare (run by .github/workflows/voice-test.yml)."""
import os
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from studio import voice as V  # noqa: E402

DEV = ("हाय स्टूडेंट्स! आज हम सी एस फ़ाइव ज़ीरो सिक्स, वेब डिज़ाइन एंड डेवलपमेंट का लेक्चर नंबर एक देखेंगे। "
       "आज हम समझेंगे कि जावा प्रोग्राम असल में चलता कैसे है। सबसे पहले कम्पाइलर आपके कोड को बाइटकोड में बदलता है, "
       "फिर जेवीएम उसे रन करती है। इसी वजह से जावा को प्लेटफ़ॉर्म इंडिपेंडेंट कहते हैं। "
       "ये सवाल एग्ज़ाम में अक्सर आता है, तो इसे अच्छी तरह याद कर लें।")
URDU = ("ہائے students! آج ہم CS506 Web Design and Development کا lecture number ایک دیکھیں گے۔ "
        "آج ہم سمجھیں گے کہ Java program اصل میں چلتا کیسے ہے۔ سب سے پہلے compiler آپ کے code کو bytecode میں بدلتا ہے، "
        "پھر JVM اسے run کرتی ہے۔ اسی وجہ سے Java کو platform independent کہتے ہیں۔")

AMAN = ("Aman speaks with {} voice, at a moderately fast pace, with a clear, engaging and expressive tone. The recording is very "
        "high quality, with the speaker's voice sounding clear and very close up, and no background noise.")
STORY = ("इस छोटे से पत्थर पर कुछ लिखा है। और इसे पढ़ने का prize है, वन मिलियन डॉलर! सौ साल से दुनिया के बड़े-बड़े experts "
         "कोशिश कर रहे हैं। तो फिर सब फ़ेल क्यों हो गए? और अब एक आदमी कहता है, कि AI ने ये code तोड़ दिया। क्या ये सच है?")

VARIANTS = [
    ("4-aman-lecture", DEV, {"voice": "parler", "speed": 1.25, "caption": AMAN.format("a warm, confident and friendly")}),
    ("5-aman-story", STORY, {"voice": "parler", "speed": 1.15, "caption": AMAN.format("a deep, low-pitched, mature and confident")}),
    ("1-parler-1.25x", DEV, {"voice": "parler", "speed": 1.25}),
    ("2-parler-1.15x", DEV, {"voice": "parler", "speed": 1.15}),
    ("3-asad-1.25x", URDU, {"voice": "asad", "speed": 1.25}),
]

out = Path(sys.argv[1] if len(sys.argv) > 1 else "samples")
out.mkdir(exist_ok=True)
custom = (os.environ.get("TEXT") or "").strip()
only = (os.environ.get("ONLY") or "").strip()
for name, text, cfg in VARIANTS:
    if only and only not in name:
        continue
    mp3 = V.make_mp3(custom or text, cfg)
    shutil.copy(mp3, out / f"{name}.mp3")
    print("made", name, round(V.duration(out / f"{name}.mp3"), 1), "s", flush=True)
