import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastfirst import base
from run import rows, run
from select_run import compact


def land(c):
    j, t, d, p = c
    v = bytearray(base) + bytes(150)
    for i in range(j, 10647):
        v[2 * i] = (v[2 * i] & 128) + 65
    for i in range(10668, 10750):
        v[2 * i + 1] = (i == t) + 2 * (i == t + d)
        v[2 * i] = 128 * ((i - t) % 2 == 0) + (
            2 if i in (t - 1, t + p + 1) else int(i <= t + p)
        )
    return v


def test(c):
    r = next(rows(run(land(c), False)))
    return -r[1], r[2], r[15], c


if __name__ == "__main__":
    cases = list(
        product(
            range(10636, 10648), range(10671, 10681), [32, 34, 36, 38], [0, 2, 4, 6]
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(r[0] == -91 for r in out), out[:3])
    Path(".local/blastland").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][1] < 6446:
        v = land(out[0][-1])
        n = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("blastland.txt").write_text(compact(v[: 2 * n]))
