import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownpulse import v
from keymap import keyboard
from run import rows, run
from select_run import compact


def modify(q):
    i, n, d, f = q
    z = bytearray(v)
    for j in range(i, i + n):
        m = 2 * (14516 + j)
        x = (z[m] & 243) | d
        if f:
            x = (x & 127) | 128 * ((j - i) % f == 0)
        z[m] = x
        z[m + 1] = (z[m + 1] & 127) | (x & 128)
    return bytes(z)


def test(q):
    z = modify(q)
    r = next(rows(run(z[: 2 * 14952], False)))
    if r[16] not in (400, 401):
        return
    a = next(
        p for p in rows(run(z[: 2 * 14953]).split("@ 14920 ", 1)[1]) if p[16] == 400
    )
    w = z[: 2 * 15100] + z[2 * (15100 + 14953 - a[0]) :]
    assert keyboard(w) == w
    p = next(rows(run(w, False)))
    return [a[0], q, a[:19], p[:19]]


if __name__ == "__main__":
    jobs = list(product(range(238, 304), [1, 2, 3, 5, 7, 10], [0, 4, 8], [0, 2, 3]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[3][1] == 91 for x in out), out[:1])
    Path("orbitentry-search.json").write_text(json.dumps(out) + "\n")
    for i, q, _, p in out:
        if p[1] == 91:
            z = modify(q)
            Path("orbitentry.txt").write_text(
                compact(z[: 2 * 15100] + z[2 * (15100 + 14953 - i) :])
            )
            break
