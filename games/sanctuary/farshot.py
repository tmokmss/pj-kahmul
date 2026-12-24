import random
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from lower import Path, encode, rows, run

src = encode(Path("ring.txt").read_text())


def test(c):
    i, j, n, d = c
    a = src[: 2 * i] + encode(f"lp l{j} ljf{n} l {d}50 lf30")
    r = next(rows(run(a, False)))
    hit = re.search(r"\|322,672,200,(\d+),", r[-1])
    if not hit or "|322,864,184," not in r[-1]:
        return
    return int(hit[1]), -r[7], r[3] // 512, r[4] // 512, r[11], r[14], c


if __name__ == "__main__":
    count, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    start = time.monotonic()
    top = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, count, 64):
            batch = [
                (
                    g.randint(5020, 5084),
                    g.randint(1, 18),
                    g.randint(1, 18),
                    g.choice(["lf", "ljf", "f", "jf"]),
                )
                for _ in range(min(64, count - i))
            ]
            top += list(filter(None, pool.map(test, batch)))
            if time.monotonic() - start > limit:
                break
    print(i + len(batch), len(top), sum(r[0] < 1000 for r in top), sorted(top)[:3])
