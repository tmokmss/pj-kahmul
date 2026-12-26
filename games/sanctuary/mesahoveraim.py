import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahover import hover, rows, run

src = hover((11516, 2, 10, 1))


def aim(q):
    changes, n = q
    v = bytearray(src)
    for i in changes:
        v[2 * i] ^= 12
    return bytes(v[: 2 * 11568] + v[2 * (11568 - 3 * n) :])


def test(q):
    v = aim(q)
    r = next(rows(run(v[: 2 * (11571 + 3 * q[1])], False)))
    if r[7] != 22:
        return
    return [r[15], q, r[:17]]


if __name__ == "__main__":
    shots = [
        i
        for i in range(11494, 11568)
        if src[2 * i] & 128 and src[2 * i] & 12 and not src[2 * i] & 64
    ]
    jobs = [((), n) for n in range(9)]
    out = []
    with ThreadPoolExecutor(4) as pool:
        for _ in range(5):
            a = sorted(filter(None, pool.map(test, jobs)))
            out.extend(a)
            print(len(jobs), a[:1], flush=True)
            winners = [
                min((t for t in out if t[1][1] == n), key=lambda t: t[0])
                for n in (0, 4, 6, 8)
            ]
            jobs = sorted(
                {
                    (tuple(sorted(set(c) ^ {i})), n)
                    for (_, (c, n), _), i in product(winners, shots)
                }
            )
    Path("mesahoveraim.json").write_text(json.dumps(sorted(out)) + "\n")
