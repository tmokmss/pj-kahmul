import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from select_run import compact

v = bytearray(encode(Path("arcpass.txt").read_text()))


def fire(c):
    start, lead, delay, turn, end = c
    b = v.copy()
    for i in range(9408, 9502):
        b[2 * i + 1] &= 252
        if i >= 9418:
            j = (i - start) % 4
            aim = 1 if j == turn else 2
            shoot = 128 if i >= start - 4 and j % 2 == 0 else 0
            b[2 * i] = aim | shoot
            b[2 * i + 1] = shoot
    for i, k in [(9409, 1), (9409 + lead, 2), (start - delay, 1), (end, 2)]:
        if lead or i > 9415:
            b[2 * i + 1] |= k
    assert keyboard(b) == b
    return b


def test(c):
    b = fire(c)
    p = next(rows(run(b[:19002], False)))
    if p[16] != 222:
        return
    a = list(rows(run(b[:19012])))
    t = next(r[0] for r in a[9420:] if r[16] == 222)
    ammo = next(r[14] for r in reversed(a[: t + 1]) if r[11] == 10)
    q = next(rows(run(b[: 2 * t] + v[19004:] + bytes(200), False)))
    return -q[1], q[2], t, -ammo, a[t + 2][15], c


if __name__ == "__main__":
    cases = list(
        product(
            range(9424, 9431),
            range(5),
            [1, 2, 3],
            range(4),
            [9477, 9480, 9481, 9484, 9485],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter((r[0], r[3]) for r in out), out[:3])
    Path(".local/lid").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        _, _, t, _, _, c = out[0]
        b = fire(c)[: 2 * t] + v[19004:] + bytes(200)
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("lid.txt").write_text(compact(b[: 2 * n]))
