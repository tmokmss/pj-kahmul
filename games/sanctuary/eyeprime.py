import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from eyeweave import variants
from keymap import keyboard
from run import encode, rows, run
from select_run import compact


def prime(q):
    v, swap, i, j = q
    z = bytearray(variants[v] + encode(".16"))
    offset = (len(variants[v]) - len(variants[0])) // 2
    for k in range(15565, 15578):
        a = 2 * (offset + k)
        fire = k in (i, j) or (k < swap and k % 2 == 0)
        z[a] = (z[a] & 127) + 128 * fire
        z[a + 1] = (z[a + 1] & 124) + 128 * fire + (k == swap)
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    r = next(rows(run(prime(q), False)))
    return [-r[1], r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            [0, 1], range(15565, 15578), range(15566, 15578), range(15570, 15579)
        )
        if q[1] <= q[2] and q[2] + 2 <= q[3]
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(x[0] == -91 for x in out), out[:1])
    Path("eyeprime-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91 and out[0][1] < 5872:
        z = prime(out[0][2])
        stop = next(t[0] for t in rows(run(z)) if t[1] == 91)
        Path("eyeprime.txt").write_text(compact(z[: 2 * stop]))
