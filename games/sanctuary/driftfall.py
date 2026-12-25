import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from random import Random

from run import encode, rows, run

base = encode(Path("stockfinish.txt").read_text())


def drift(c):
    r, t, h, u, k = c
    return base[: 2 * r] + encode(f"r{t - r} rj{h} r{u - t - h} uj{k} r4 rjf61")


def test(c):
    b = drift(c)
    a = next(rows(run(b, False)))
    if "900," in a[-1].split("|")[0]:
        return a[2], -a[7], a[3], a[4], a[8], c


if __name__ == "__main__":
    g = Random(775)
    cases = [
        (
            g.randint(358, 387),
            g.randint(388, 398),
            g.randint(2, 15),
            g.randint(416, 444),
            g.randint(14, 26),
        )
        for _ in range(4000)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[1] for z in out), out[:2])
    Path(".local/driftfall").write_text(json.dumps(out))
