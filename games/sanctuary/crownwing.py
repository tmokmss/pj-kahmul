import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownpulse import pulse, v
from keymap import keyboard
from run import rows, run
from select_run import compact


def wing(q):
    c, t, start, n, d = q
    b = bytearray(pulse(c)[: 2 * t] + v[2 * 14516 :])
    for k in range(t + start, t + start + n):
        x = (b[2 * k] & 3) | d | 128 * ((k - t - start) % 2 == 0)
        b[2 * k] = x
        b[2 * k + 1] = x & 128
    return bytes(b)


def test(q):
    z = wing(q)
    p = next(rows(run(z[: 2 * (q[1] + 287)], False)))
    if p[7] < 15 or p[7] == 21:
        return
    r = next(rows(run(z, False)))
    return [-r[1], r[2], q, p[:19], r[:19]]


if __name__ == "__main__":
    jobs = [
        (c, t, i, n, d)
        for c, t in [
            ((14440, 14502, 0, 14436), 14511),
            ((14438, 14496, 0, 14438), 14515),
        ]
        for i, n, d in product(range(0, 241, 4), [2, 8, 20, 40, 80, 120], [0, 4, 8])
        if i + n <= 244
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("crownwing-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        z = wing(out[0][2])
        assert keyboard(z) == z
        Path("crownwing.txt").write_text(compact(z))
