import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run

base = encode(Path("slitsalvo.txt").read_text())


def trial(c):
    gap, d, mode = c
    b = bytearray(base[:12912] + bytes(2 * gap) + base[12912:13460])
    t = 6482 + gap + d
    for i in range(t, t + 11):
        if mode == 1 or (mode == 2 and (i - t) % 2 == 0):
            b[2 * i] = (b[2 * i] & 251) | 8
    a = list(rows(run(b)))

    def first(pred):
        return next((r[:3] for r in a[6400:] if pred(r)), None)

    death = first(lambda r: r[-1].startswith("Running(1000, 0)"))
    fall = first(lambda r: r[16] == 510)
    opened = first(lambda r: r[16] == 510 and r[18] > 81920)
    exit_event = first(lambda r: r[-1].startswith("Running(110, 0)"))
    return c, death, fall, opened, exit_event


if __name__ == "__main__":
    cases = list(product(range(10), range(-10, 11), range(3)))
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(trial, cases))
    print(len(out), Counter(tuple(bool(z) for z in r[1:]) for r in out))
    print(
        Counter(
            (b[2] - a[2], d[2] - a[2], e[2] - a[2])
            for _, a, b, d, e in out
            if a and b and d and e
        )
    )
    print(out[0])
    Path("pressorder.json").write_text(json.dumps(out) + "\n")
