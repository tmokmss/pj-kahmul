import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from snakesupply import base


def change(c):
    t, end, a, b = c
    w = bytearray(base)
    for i in range(8810, 8918, 2):
        w[2 * i + 1] &= 252
        if t <= i < end:
            w[2 * i + 1] |= 1 if (i - t) % 4 == 0 else 2
    for i in range(a, b) if a else ():
        w[2 * i] = (w[2 * i] & 243) | 8
    return w


def test(c):
    w = change(c)
    r = next(rows(run(w[:17864], False)))
    hp = int(r[-1].split("|340,")[1].split(",")[2])
    if "WaitTicks(900," not in r[-1]:
        return hp, 0, c

    delta = 300 - int(r[-1].split(")")[0].split(",")[-1])
    v = w[: 2 * (8933 - delta)] + base[17866:]
    r = next(rows(run(v, False)))
    assert keyboard(v) == v
    return hp, delta, c, r[1], r[2], r[7]


if __name__ == "__main__":
    cases = [
        (t, t + n, a, a + 1)
        for t, n, a in product(
            range(8818, 8847, 2), range(52, 73, 4), [0, *range(8821, 8862, 2)]
        )
        if t + n <= 8918
    ]
    assert base == change((8842, 8906, 0, 1))
    cases.extend(
        (t, t + n, a, a + 1)
        for t, n, a in product(
            range(8834, 8847, 2), [56, 60, 64, 68], range(8820, 8862, 2)
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = list(pool.map(test, cases))
    print(len(cases), len(out), out[:3])
    Path("plungeshot.json").write_text(json.dumps(out) + "\n")
