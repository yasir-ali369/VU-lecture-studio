"""Make the voice for part of the lectures (GitHub runs 8 of these in parallel), into .cache/tts with the
same cache keys the renderer uses.   python tools/narrate_shard.py SHARD N_SHARDS lecture.json [...]"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from studio import voice as V  # noqa: E402
from studio.render import prepare  # noqa: E402

k, n, files = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3:]
jobs = []
for f in files:
    lec, cfg, sub, vcfg, beats = prepare(f)
    jobs += [(b["say"], vcfg) for b in beats if b.get("say", "").strip()]
mine = [j for i, j in enumerate(jobs) if i % n == k]
t0 = time.time()
for j, (text, vcfg) in enumerate(mine):
    V.make_mp3(text, vcfg)
    print(f"shard {k}: {j + 1}/{len(mine)} done, {(time.time() - t0) / 60:.1f} min", flush=True)
