import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from select_run import compact
from speedlift import build
from speedlimits import keyboard, rows, run


def burst(c):
    n, k, shots, b, aim = c
    w = build((10557, n, 1, k))
    for i in range(10572, 10572 + 2 * shots, 2):
        w[2 * i] |= 128
        w[2 * i + 1] |= 128
    for i in range(10626, 10633):
        w[2 * i] = (w[2 * i] & 128) | (1 if i < 10630 else 0)
        w[2 * i + 1] &= 128
    w[2 * b + 1] |= 1
    if aim:
        w[2 * b] |= 2
    assert keyboard(w) == w
    return w + bytes(300)


def test(c):
    r = next(rows(run(burst(c), False)))
    return -r[1], r[2], r[15], c


if __name__ == "__main__":
    cases = [
        (n, k, s, b, d)
        for n, k in [(3, 13), (6, 10), (7, 10), (3, 11), (6, 9)]
        for s, b, d in product(range(27), range(10625, 10632), (0, 1))
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(r[0] == -91 for r in out), out[:4])
    Path(".local/speedburst").write_text(json.dumps(out))
    if out[0][0] == -91:
        w = burst(out[0][-1])
        a = list(rows(run(w)))
        end = next(p[0] for p in a if p[1] == 91)
        Path("speedburst.txt").write_text(compact(w[: 2 * end]))
