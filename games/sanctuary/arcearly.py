import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcjoin import compact, join, rows, run, w
from keymap import keyboard
from run import encode


def change(x):
    c, t, h = x
    v = join(c, 0)[: 2 * 6166]
    v[2 * 5937 + 1] &= 253
    v[2 * t + 1] |= 2
    for i in range(5953 - h, 5953):
        v[2 * i] &= 127
        v[2 * i + 1] &= 127
    v += encode("usb u " * 8)
    assert keyboard(v) == v
    return v


def test(x):
    v = change(x)
    p = next(rows(run(v, False)))
    if p[16] != 501:
        return
    t = next(r[0] for r in rows(run(v)) if r[16] == 501)
    q = next(rows(run(v[: 2 * t] + w[2 * 6179 :] + bytes(200), False)))
    return -q[1], q[2], t, x, q[0]


if __name__ == "__main__":
    cases = list(
        product(
            [
                (3, 1, 1, 5592),
                (0, 3, 1, 5592),
                (0, 1, 1, 5592),
                (1, 1, 2, 5592),
                (1, 1, 1, 5592),
            ],
            range(5908, 5931),
            range(0, 27, 4),
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(r[0] == -91 for r in out), out[:4])
    Path(".local/arcearly").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        _, _, t, x, n = out[0]
        Path("arcearly.txt").write_text(
            compact((change(x)[: 2 * t] + w[2 * 6179 :])[: 2 * n])
        )
