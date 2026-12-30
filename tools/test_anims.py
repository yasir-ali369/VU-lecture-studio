"""Draw every anim stage of a lecture JSON at 1001 values of t, to catch crashes before the voice is made.
Usage: python tools/test_anims.py subjects/CS501/lectures/L23.json"""
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from studio import anims, slides as S  # noqa: E402

for path in sys.argv[1:]:
    lec = json.loads(Path(path).read_text(encoding="utf-8"))
    sub = json.loads((ROOT / "subjects" / lec["subject"] / "subject.json").read_text(encoding="utf-8"))
    S.set_theme(lec.get("theme") or sub["theme"])
    img = Image.new("RGB", (S.W, S.H))
    for s in lec["slides"]:
        if s["type"] == "anim":
            for st in s["steps"]:
                for i in range(1001):
                    anims.draw(img, s, st["stage"], i / 1000, 250)
            print("ok", s["preset"], len(s["steps"]), "stages")
