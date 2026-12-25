import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from phaseaim import aim
from phasefinish import finish
from run import rows, run
from select_run import compact


def shot(c):
    m, t, n, d = c
    v = finish((0, 10723, 38, 1)) if m else aim((9959, 3, 4))
    for i in range(t, t + 6 * n, 6):
        v[2 * i] |= 128 + d
    return v


def test(c):
    v = shot(c)
    e = next(rows(run(v, False)))
    return -e[1], e[2], e[15], c


if __name__ == "__main__":
    cases = list(product(range(2), [10100, 10300], range(27), [0, 4, 8]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(cases), out[:3])
    Path(".local/phaseshot").write_text(json.dumps(out))
    control = shot((0, 10100, 0, 4))
    end = next(r[0] for r in rows(run(control)) if r[1] == 91)
    Path("phasecontrol.txt").write_text(compact(control[: 2 * end]))
    if out[0][0] == -91 and out[0][1] < 6490:
        v = shot(out[0][-1])
        t = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("phaseshot.txt").write_text(compact(v[: 2 * t]))
