import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from ledgeaim import aim, encode, rows, run, v
from select_run import compact


def turn(c):
    walk, first, right, back, phase = c
    b = aim((19, 8, 4, 9, 0))[: 2 * (3458 + walk)]
    b += encode(f"l ljo{first} l ljo{right} r{back}")
    b += v[2 * (3517 + phase) : 2 * 3650]
    b += v[2 * (3650 + len(b) // 2 - 3628) :] + bytes(120)
    return b


def test(c):
    b = turn(c)
    p = next(rows(run(b[: 2 * 3559], False)))
    if p[7] != 30 or not any(
        s.startswith("322,1792,") and s.strip().endswith(",2") for s in p[-1].split("|")
    ):
        return
    q = next(rows(run(b[: 2 * 3807], False)))
    ok = any(
        s.startswith("322,1584,") and s.strip().endswith(",2") for s in q[-1].split("|")
    )
    return -int(ok), q[:11], c


def finish(r):
    p = next(rows(run(turn(r[-1]), False)))
    return -p[1], p[2], p[3], r[-1]


if __name__ == "__main__":
    cases = list(
        product(range(1, 6), range(1, 4), range(18, 25), range(11, 20), range(0, 5, 2))
    )
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
        del os.environ["HAZARDS"]
        final = sorted(pool.map(finish, [r for r in out if r[0] < 0]))
    print(len(cases), len(out), len(final), final[:3])
    Path(".local/ledgeturn").write_text(json.dumps([out, final]))
    if final and final[0][0] == -91:
        b = turn(final[0][-1])
        end = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("ledgeturn.txt").write_text(compact(b[: 2 * end]))
