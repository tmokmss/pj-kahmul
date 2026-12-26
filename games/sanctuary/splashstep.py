import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from orbitsplash import splash
from run import rows, run
from select_run import compact

sources = [splash(q) for q in [(366, 3, 2), (407, 9, 8), (411, 9, 4)]]


def step(q):
    n, h, j, k, l = q
    z = bytearray(sources[n])
    for i in range(15198, 15214):
        z[2 * i] = 2 * (i < h)
    for i in range(15515, 15584):
        a = 2 * i
        x = z[a]
        if i <= 15546:
            x = (x & 191) | 64 * (i >= j)
        if 15553 <= i < 15584:
            x = (x & 252) | int(i >= k)
        if i >= 15578:
            x = (x & 191) | 64 * (i < l)
        z[a] = x
        z[a + 1] = (z[a + 1] & 191) | (x & 64)
    return bytes(z[: 2 * 15100] + z[2 * (15101 + (n == 0)) :])


def test(q):
    z = step(q)
    r = next(rows(run(z, False)))
    if r[1] == 91 or r[15] == 0 or r[2] >= 5880 and r[15] <= 300:
        return [-r[1], r[2], q, r[:19]]


if __name__ == "__main__":
    jobs = [
        (n, h, j, k, l)
        for n in range(3)
        for h, j, k, l in product(
            range(15202, 15212) if n == 0 else [15206],
            range(15518, 15529),
            range(15554, 15563),
            range(15581, 15585),
        )
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("splashstep-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        z = step(out[0][2])
        assert keyboard(z) == z
        end = next(r[0] for r in rows(run(z)) if r[1] == 91)
        Path("splashstep.txt").write_text(compact(z[: 2 * end]))
