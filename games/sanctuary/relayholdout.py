import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from adaptive import unpack
from relaylive import compact, encode, keyboard, live, rows, run, shoot, w


def test(c):
    start = shoot((*c, 1))[: 6179 * 2]
    fixed = start + w[2 * 6179 :]

    def replay(a):
        assert keyboard(a) == a
        return next(rows(run(a + bytes(300), False)))[:8]

    actions = unpack(start[2 * 6150 :])

    def choose(r, history):
        if r[16] == 501:
            return
        if len(history) < len(actions):
            return actions[len(history)]
        return "usb" if (r[0] - 6179) % 2 == 0 else "u"

    keys, r = live(compact(start[: 2 * 6150]), choose, 210)
    original = replay(fixed)
    if r[16] != 501:
        return c, None, original, None, None
    adapted = encode(keys) + w[2 * 6179 :]
    silent = start + bytes(2 * 180)
    a = list(rows(run(silent)))
    t = next((p[0] for p in a[6150:] if p[16] == 501), None)
    delayed = replay(silent[: 2 * t] + w[2 * 6179 :]) if t else None
    return c, r[0], original, delayed, replay(adapted)


if __name__ == "__main__":
    cases = list(
        product(
            [6067, 6069, 6075, 6077, 6079], [3, 5, 7, 9], [6124, 6125, 6133, 6134, 6136]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(test, cases))
    for j in [2, 3, 4]:
        print(
            Counter(r[j][1] if r[j] else None for r in out),
            Counter(r[j][2] for r in out if r[j] and r[j][1] == 91),
        )
    Path("relayholdout.json").write_text(json.dumps(out) + "\n")
