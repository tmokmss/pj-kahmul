import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from ledgeaim import aim, encode, rows, run, v
from select_run import compact


def sync(c):
    t, land, k, delta, gap = c
    start = land + delta
    rest = 3730 + t - 3482 + gap
    b = aim(k)[: 2 * start] + v[2 * 3476 : 2 * 3650]
    b += encode(f"l{rest - len(b) // 2}")
    return b + v[2 * 3730 :] + bytes(120)


def test(c):
    p = next(rows(run(sync(c), False)))
    return -p[1], p[2], p[3], p[0], c


if __name__ == "__main__":
    seen = {}
    for t, p, k in json.loads(Path(".local/ledgeaim").read_text()):
        if abs(p[3] - 962008) < 4800 and p[5] == -831 and p[7] == 40:
            seen.setdefault((p[0], p[3], t), [t, p[0], k])
    cases = [
        (*r, d, g) for r, d, g in product(seen.values(), range(-2, 6), range(-1, 3))
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(cases), Counter(r[0] for r in out), out[:3])
    Path(".local/ledgesync").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        b = sync(out[0][-1])
        end = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("ledgesync.txt").write_text(compact(b[: 2 * end]))
