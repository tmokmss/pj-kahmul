import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastfirst import change
from run import rows, run
from select_run import compact


def turn(c):
    t, d, start, p, w = c
    v = change((t, d - t, 10683, 1))
    for i in range(start, 10722):
        v[2 * i] = (v[2 * i] & 128) + (1 if (i - p) % 4 == 0 else w)
    return v


def test(c):
    r = next(rows(run(turn(c), False)))
    return -r[1], r[2], r[15], c


if __name__ == "__main__":
    cases = list(
        product(
            range(10672, 10682),
            [10710, 10712, 10714, 10716],
            [10676, 10678, 10680, 10682, 10684],
            range(4),
            [0, 2],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(r[0] == -91 for r in out), out[:3])
    Path(".local/blastturn").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][1] < 6446:
        v = turn(out[0][-1])
        n = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("blastturn.txt").write_text(compact(v[: 2 * n]))
