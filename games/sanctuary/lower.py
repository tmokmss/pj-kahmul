import os
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run

os.environ["HAZARDS"] = "1"
k = encode(Path("capsule.txt").read_text())


def test(item):
    i, s = item
    b = k[: i * 2] + encode(s)
    r = next(rows(run(b, False)))
    if r[7] and r[3] < 1000 * 512:
        return (
            r[2] + (r[3] / 512 - 877) / 2 - min(r[7], 15) * 0.5,
            r[7],
            r[3] // 512,
            r[4] // 512,
            r[11:13],
            i,
            s,
        )


def gen(g):
    i = g.randint(4955, 5014)
    s = " ".join(
        g.choice(["ljf", "lf", "ljf", "lf", "l", "luf", "ljf"]) + str(g.randint(2, 53))
        for _ in range(5)
    )
    s += " " + " ".join(
        g.choice(["ljf", "lf", "ljf", "lf", "l", "ljf"]) + str(g.randint(1, 23))
        for _ in range(9)
    )
    return i, s + " ljf65"


if __name__ == "__main__":
    n, t, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    best = []
    with ThreadPoolExecutor(7) as pool:
        for i in range(0, n, 100):
            best = sorted(
                best
                + list(
                    filter(
                        None, pool.map(test, [gen(g) for _ in range(min(100, n - i))])
                    )
                )
            )[:30]
            if best:
                print(i, best[0], flush=True)
                Path(".local/low").write_text(repr(best))
            if time.monotonic() - start > t:
                break
    print(i, time.monotonic() - start)
