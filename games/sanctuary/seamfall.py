import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run
from seamglide import base
from select_run import compact

aligned = encode(Path("seamjoin.txt").read_text())[:12452] + base[12494:]


def fall(c):
    stop, left, t = c
    v = bytearray(aligned[:12892])
    for i in range(6327, 6390):
        v[2 * i] = (v[2 * i] & 128) | (
            72 if i == t else 2 if i < stop else 1 if i >= left else 0
        )
    return v


def test(c):
    v = fall(c)
    a = next(rows(run(v, False)))
    if a[1] == 85 and a[2] < 4130:
        t = next(r[0] for r in rows(run(v)) if r[1] == 85)
        e = next(rows(run(v[: 2 * t] + base[12926:], False)))
        return -e[1], e[2], t, c


if __name__ == "__main__":
    cases = list(product(range(6327, 6340), range(6340, 6358), range(6360, 6373)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/seamfall").write_text(json.dumps(out))
    v = aligned
    if out and out[0][0] == -91 and out[0][1] < 6452:
        v = fall(out[0][-1])[: 2 * out[0][2]] + base[12926:]
    Path("seamfall.txt").write_text(compact(v))
