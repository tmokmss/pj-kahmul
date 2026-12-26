import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from curlyline import best, line, rows, run


def test(q):
    v = line(q) + best[22350:]
    a = list(rows(run(v)))
    ammo = [
        next((r[:15] for r in a[i:] if r[11] == 10), None)
        for i in [11175, 12000, 12694, 14442, 16693, 17755]
    ]
    return [q, ammo, a[-1][:19]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q for t, b, q, r in json.loads(Path("curlyline.json").read_text()) if b == -24
    ]
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, jobs))
    print(
        len(jobs),
        {tuple(r[14] if r else None for r in a) + (p[1], p[2]) for q, a, p in out},
    )
    Path("curlyreserve.json").write_text(json.dumps(out) + "\n")
