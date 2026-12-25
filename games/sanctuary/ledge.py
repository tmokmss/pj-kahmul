import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run

v = bytearray(encode(Path("lidtrim.txt").read_text()))


def route(c):
    start, jump, h = c
    b = v[: 2 * start] + encode(f"ljo{jump - start - 1} l ljsob{h}") + v[2 * 3403 :]
    assert keyboard(b) == b
    return b


def test(c):
    b = route(c)
    d = 3403 - c[1] - c[2]
    a = list(rows(run(b[: 2 * (3860 - d)])))
    early = next(
        (
            p[0]
            for p in a[3360:3404]
            if p[3] <= 2020 * 512 and p[4] <= 104 * 512 and p[8] == 50
        ),
        None,
    )
    times = [
        next(
            (
                p[0]
                for p in a[3420:]
                if any(
                    s.startswith(f"322,{x},") and s.strip().endswith(",2")
                    for s in p[-1].split("|")
                )
            ),
            9999,
        )
        for x in (1648, 1792, 1584)
    ]
    return *times, early, c, a[3476 - d][3:9], a[-1][:10]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(product(range(3319, 3325), range(3366, 3375), range(17, 28)))
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(test, cases))
    print(len(out), sum(x[3] != None for x in out), sum(x[0] < 3482 for x in out))
    print(sorted(out, key=lambda r: r[:3])[:2], sorted(out, key=lambda r: r[2])[:2])
    Path(".local/ledge").write_text(json.dumps(out))
