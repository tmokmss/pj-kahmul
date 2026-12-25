import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from phasefinish import finish
from run import rows, run
from select_run import compact


def turn(c):
    t, r, l, w = c
    v = finish((0, t, w, 1))
    for i in range(10713, 10734):
        v[2 * i] = v[2 * i] & 128 | (2 if i == r else 1 if i == l or i < r else 0)
    return v


def test(c):
    v = turn(c)
    a = next(rows(run(v[:21500], False)))
    if a[15] < 500:
        e = next(rows(run(v, False)))
        return -e[1], e[2], a[15], c


if __name__ == "__main__":
    cases = list(
        product(range(10716, 10726), range(10716, 10726), range(10718, 10730), [38, 40])
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/phaseturn").write_text(json.dumps(out))
    if out and out[0][0] == -91 and out[0][1] < 6490:
        v = turn(out[0][-1])
        t = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("phaseturn.txt").write_text(compact(v[: 2 * t]))
