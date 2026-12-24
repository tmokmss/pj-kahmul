import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from lower import Path, encode, rows, run

src = encode(Path("bridge.txt").read_text())


def test(c):
    i, n, m, d, gap, hold = c
    a = src[: 2 * i] + encode(
        f"lq lf{n} ljf{m} l ljf{d} lf{gap} " + f"ljf2 lf{hold} " * 17
    )
    z = next(rows(run(a, False)))
    if "|322,336,184,968,2" not in z[-1]:
        return
    r = next(r for r in rows(run(a)) if "|322,336,184,968,2" in r[-1])
    return r[0], -r[7], c, a


if __name__ == "__main__":
    num, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    start = time.monotonic()
    top = []
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, num, 64):
            batch = [
                (
                    g.randint(6432, 6438),
                    g.randint(6, 14),
                    g.randint(10, 26),
                    g.randint(8, 25),
                    g.randint(1, 12),
                    g.randint(2, 9),
                )
                for _ in range(min(64, num - j))
            ]
            top = sorted(top + list(filter(None, pool.map(test, batch))))[:12]
            if top:
                print(j, top[0][:3], flush=True)
            if time.monotonic() - start > limit:
                break


def reproduce():
    t, _, _, a = test((6434, 8, 21, 17, 9, 8))
    assert t == 6524
    b = a[: 2 * (t + 37)] + encode("rp rjf20 r rjf39 lf9 uf150")
    b = b[: 2 * (t + 180)] + src[2 * (6548 + 180) :]
    assert b == encode(Path("retreat.txt").read_text())
    print(next(rows(run(b, False)))[:8])
