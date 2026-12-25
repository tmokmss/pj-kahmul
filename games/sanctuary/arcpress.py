import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcjoin import compact, join, rows, run, w
from keymap import keyboard
from run import encode


def attack(x):
    c, t, n, h = x
    v = join(c, 0)[: 2 * 6166]
    for i in range(5948, 5985):
        j = 2 * i
        v[j] &= 123
        v[j + 1] &= 127
        if i in range(t, t + n * h, h):
            v[j] |= 132
            v[j + 1] |= 128
    v += encode("usb u " * 8)
    assert keyboard(v) == v
    return v


def test(x):
    v = attack(x)
    p = next(rows(run(v, False)))
    if p[16] != 501:
        return
    t = next(r[0] for r in rows(run(v)) if r[16] == 501)
    q = next(rows(run(v[: 2 * t] + w[2 * 6179 :] + bytes(200), False)))
    return -q[1], q[2], t, x, q[0]


if __name__ == "__main__":
    cases = [
        x
        for x in product(
            [
                (0, 3, 1, 5592),
                (3, 1, 1, 5592),
                (0, 1, 1, 5592),
                (1, 1, 2, 5592),
                (1, 1, 1, 5592),
            ],
            range(5949, 5963),
            range(2, 6),
            range(4, 9),
        )
        if x[1] + (x[2] - 1) * x[3] < 5985
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(r[0] == -91 for r in out), out[:4])
    Path(".local/arcpress").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        _, _, t, x, n = out[0]
        Path("arcpress.txt").write_text(
            compact((attack(x)[: 2 * t] + w[2 * 6179 :])[: 2 * n])
        )
