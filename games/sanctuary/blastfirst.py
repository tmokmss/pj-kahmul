import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run
from select_run import compact

base = encode(Path("seamdoor.txt").read_text())


def change(c):
    t, d, j, offset = c
    v = bytearray(base)
    for i in range(10660, 10750):
        v[2 * i + 1] = (i == t) + 2 * (i == t + d)
        if i >= j and i <= 10682:
            v[2 * i] = (v[2 * i] & 128) + 1
        if i >= t - 1:
            v[2 * i] = (v[2 * i] & 127) + 128 * ((i - t - offset) % 2 == 0)
    return v


def test(c):
    a = next(rows(run(change(c), False)))
    return -a[1], a[2], a[15], c


if __name__ == "__main__":
    cases = list(
        product(
            range(10663, 10682),
            [30, 32, 34, 36, 38, 40],
            [10668, 10678, 10680, 10683],
            [0, 1],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(r[0] == -91 for r in out), out[:3])
    Path(".local/blastfirst").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][1] < 6446:
        v = change(out[0][-1])
        n = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("blastfirst.txt").write_text(compact(v[: 2 * n]))
