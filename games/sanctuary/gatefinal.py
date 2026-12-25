import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gatepress import press
from run import rows, run
from select_run import compact


def final(c):
    t, w, n = c
    v = press((6095, 6231)) + bytes(120)
    for i in range(10089, 10189, 6):
        v[2 * i] = (v[2 * i] & 3) | (132 if i < 10089 + 6 * n else 0)
    for i in range(10704, 10755):
        v[2 * i + 1] = int(i == t) + 2 * int(i == t + w)
        if i >= t:
            v[2 * i] = 128 * ((i - t) % 2 == 0) + (v[2 * i] & 127)
    return v


def test(c):
    e = next(rows(run(final(c), False)))
    return -e[1], e[2], e[15], c


if __name__ == "__main__":
    assert final((10710, 34, 3)) == press((6095, 6231)) + bytes(120)
    cases = list(product(range(10704, 10715), range(28, 37), range(11)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(cases), out[:2])
    Path(".local/gatefinal").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][1] < 6488:
        v = final(out[0][-1])
        t = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("gatefinal.txt").write_text(compact(v[: 2 * t]))
