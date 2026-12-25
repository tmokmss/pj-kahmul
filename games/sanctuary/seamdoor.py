import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run
from seamfall import aligned
from seamstep import step
from select_run import compact


def door(c):
    j, h, f, d = c
    return (
        step((0, 12, 30, 2))[: 2 * j]
        + encode("rj") * h
        + encode("r")
        + encode("rj") * f
        + encode("r") * d
        + encode("d rs37")
    )


def test(c):
    v = door(c)
    a = next(rows(run(v, False)))
    if a[1] == 87 and a[2] < 4376:
        t = len(v) // 2 - 4
        v = v[: 2 * t] + aligned[15150:]
        e = next(rows(run(v, False)))
        return -e[1], e[2], t, c


if __name__ == "__main__":
    cases = [
        c
        for c in product(range(7490, 7501), range(12, 21), range(17, 29), range(1, 9))
        if sum(c) + 1 < 7541
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/seamdoor").write_text(json.dumps(out))
    if out and out[0][0] == -91 and out[0][1] < 6452:
        Path("seamdoor.txt").write_text(
            compact(door(out[0][-1])[: 2 * out[0][2]] + aligned[15150:])
        )
