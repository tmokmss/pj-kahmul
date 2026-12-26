import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlycarry import best, keyboard, offset, rows, run
from curlydevil import base
from curlyimpact import impact, k


def timing(q):
    pause, launch, step = q
    w = bytearray(best)
    for i in range(16747, 16781):
        u = 2 * (offset + i)
        w[u : u + 2] = base[u : u + 2]
        if 16749 + pause <= i < 16779 + pause:
            w[u] &= 115
            w[u + 1] &= 127
    for i in range(17035, 17041):
        u = 2 * (offset + i)
        jump = 64 * (i >= 17037 + launch)
        w[u] = (w[u] & 191) | jump
        w[u + 1] = (w[u + 1] & 191) | jump
    v = impact((17684, 1, 0))
    for i in range(17677, 17686):
        u = 2 * (k + i)
        w[u] = v[u]
        if 17679 + step <= i < 17684 + step:
            w[u] = (w[u] & 252) | 2
    assert keyboard(w) == w
    return bytes(w)


def test(q):
    w = timing(q)
    return [q, next(rows(run(w, False)))[:17]]


if __name__ == "__main__":
    assert timing((0, 0, 0)) == best
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, product(range(-2, 3), repeat=3)))
    print(
        len(out),
        sum(p[1] == 91 for q, p in out),
        [q for q, p in out if p[1:3] == [91, 5790]],
    )
    Path("curlyfinishwindow.json").write_text(json.dumps(out) + "\n")
