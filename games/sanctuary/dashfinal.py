import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from dashjoin import build
from keymap import keyboard
from run import rows, run
from select_run import compact

source = build(
    *next(
        case
        for result, case in json.loads(Path(".local/dashjoin").read_text())
        if result and result[1][16] == 421
    )
)


def finish(c):
    t, n, s, e = c
    w = bytearray(source + bytes(240))
    for i in range(t - 6, t - 6 + n):
        w[i * 2] &= 127
        w[i * 2 + 1] &= 127
    for i in range(10620 - 6, 10698 - 6):
        w[i * 2 + 1] &= 252
    w[2 * (s - 6) + 1] |= 1
    w[2 * (e - 6) + 1] |= 2
    return w


def test(c):
    r = next(rows(run(finish(c), False)))
    return -r[1], r[2], r[15], c


if __name__ == "__main__":
    cases = list(
        product(
            [10470, 10555, 10605, 10620],
            range(0, 30, 2),
            [10631, 10632, 10633, 10634, 10635],
            [10664, 10668, 10674, 10680, 10690],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(out[:2], sum(z[0] == -91 for z in out))
    Path(".local/dashfinal").write_text(json.dumps(out))
    if out[0][0] == -91:
        w = finish(out[0][-1])
        n = next(r[0] for r in rows(run(w)) if r[1] == 91)
        assert keyboard(w) == w
        Path("dashfinal.txt").write_text(compact(w[: 2 * n]))
