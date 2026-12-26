import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from select_run import compact
from splashfour import two

routes = [two(q) for q in [(409, 7, 4), (424, 1, 1)]]


def land(q):
    n, h, j, k, l = q
    z = bytearray(routes[n])
    for i in range(15190, 15220):
        z[2 * i] = 2 * (i < h)
    for i in range(15510, 15582):
        a = 2 * i
        x = z[a]
        if i <= 15544:
            x = (x & 191) | 64 * (i >= j)
        if i >= 15549:
            x = (x & 252) | int(i >= k)
        if i >= 15575:
            x = (x & 191) | 64 * (i < l)
        z[a] = x
        z[a + 1] = (z[a + 1] & 191) | (x & 64)
    return bytes(z[: 2 * 15100] + z[2 * (15103 - 2 * n) :])


def test(q):
    z = land(q)
    r = next(rows(run(z, False)))
    if r[1] == 91 or r[15] == 0 or r[2] >= 5879 and r[15] < 250:
        return [-r[1], r[2], q, r[:19]]


if __name__ == "__main__":
    jobs = [
        (n, h, j, k, l)
        for n in (0, 1)
        for h, j, k, l in product(
            range(15207, 15213),
            range(15517, 15525),
            range(15549, 15558),
            range(15579, 15583),
        )
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("splashland-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        z = land(out[0][2])
        assert keyboard(z) == z
        end = next(r[0] for r in rows(run(z)) if r[1] == 91)
        Path("splashland.txt").write_text(compact(z[: 2 * end]))
