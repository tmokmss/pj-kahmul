import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from select_run import compact

lap = encode(Path("lap.txt").read_text())
old = encode(Path("retreat.txt").read_text())
prefix = (lap[: 2 * 11454] + encode("uf550"))[: 2 * (12370 - 444)] + old[
    2 * 12370 : 2 * 12520
]


def test(c):
    i, n, m, j, d = c
    b = prefix[: 2 * i] + encode(f"lf{n} {d}{m} rf{j} df270 .230")
    r = next(rows(run(b, False)))
    if r[1] == 91:
        return r[2], c, r[7], b
    return 9000 + r[15], c, r[0], b


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    start = time.monotonic()
    best = 20000
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, n, 60):
            batch = [
                (
                    g.randint(12061, 12076),
                    g.randint(1, 7),
                    g.randint(12, 71),
                    g.randint(1, 16),
                    g.choice(["f", "f", "uf", "lf", "luf", "ljf"]),
                )
                for _ in range(min(60, n - j))
            ]
            s, c, h, b = min(pool.map(test, batch))
            if s < best:
                print(j, s, c, h, flush=True)
                best = s
                if s < 9000:
                    end = next(r[0] for r in rows(run(b)) if r[1] == 91)
                    Path(".local/side" + str(s)).write_text(compact(b[: end * 2]))
            if time.monotonic() - start > limit:
                break
