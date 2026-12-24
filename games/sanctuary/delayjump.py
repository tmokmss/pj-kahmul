import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from floorwait import Path, compact, make, rows, run


def test(c):
    b = make(c)
    r = next(rows(run(b, False)))
    if r[0] >= 11770:
        return r[1], r[2], r[7], r[15], c


def gen(g):
    n = g.randint(162, 193)
    return (
        n,
        g.randint(11525, 11572) - 10975 - n,
        g.randint(7, 29),
        g.randint(1, 32),
        g.randint(30, 82),
        "luf",
    )


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    best = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, n, 64):
            batch = [gen(g) for _ in range(min(64, n - i))]
            best = sorted(
                best + list(filter(None, pool.map(test, batch))),
                key=lambda z: (z[0] != 91, z[3], z[1]),
            )[:8]
            if best:
                print(i, best[0], flush=True)
                Path(".local/delayed").write_text(compact(make(best[0][-1])))
            if time.monotonic() - start > limit or best and best[0][0] == 91:
                break
    print(i + len(batch), best[:3])
