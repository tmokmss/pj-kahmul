import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from select_run import compact
from splashcheck import z


def two(q):
    i, h, d = q
    w = bytearray(z)
    k = 2 * (14516 + i)
    w[k - 1] |= 1
    w[k - 2] &= 127
    w[k - 1] &= 127
    w[k] = (w[k] & 64) | d | 128
    w[k + 1] |= 128
    w[k + 2 * h - 1] |= 2
    return bytes(w)


def test(q):
    w = two(q)
    r = next(rows(run(w[: 2 * 14950], False)))
    if r[16] not in (400, 401):
        return
    p = next(
        p for p in rows(run(w[: 2 * 14951]).split("@ 14910 ", 1)[1]) if p[16] == 400
    )
    b = w[: 2 * 15100] + w[2 * (15100 + 14951 - p[0]) :]
    assert keyboard(b) == b
    a = next(rows(run(b, False)))
    return [p[0], q, p[:19], a[:19]]


if __name__ == "__main__":
    jobs = list(product(range(370, 426), [1, 2, 3, 5, 7], [1, 2, 4, 8]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[1] == 91 for _, _, _, r in out), out[:1])
    Path("splashfour-search.json").write_text(json.dumps(out) + "\n")
    for i, q, _, r in out:
        if r[1] == 91:
            w = two(q)
            Path("splashfour.txt").write_text(
                compact(w[: 2 * 15100] + w[2 * (15100 + 14951 - i) :])
            )
            break
