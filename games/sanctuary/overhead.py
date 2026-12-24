import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from select_run import compact

src = encode(Path("sidestep.txt").read_text())


def test(case):
    i, n, j, t, d = case
    b = src[: 2 * i] + encode(f"{d}{n} rf{j} {t}90 df35 .232")
    z = next(rows(run(b, False)))
    if z[1] == 91:
        return z[2], case, b


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    start = time.monotonic()
    best = 8034
    finished = 0
    with ThreadPoolExecutor(6) as pool:
        for k in range(0, n, 60):
            batch = [
                (
                    g.randint(12182, 12215),
                    g.randint(1, 24),
                    g.randint(1, 18),
                    g.choice(["df", "df", "f", "lf", "jf"]),
                    g.choice(["rjf", "jf", "ujf", "rjf", "rf"]),
                )
                for _ in range(min(n - k, 60))
            ]
            for s, case, b in sorted(filter(None, pool.map(test, batch))):
                finished += 1
                if s < best:
                    best = s
                    print(k, s, case, flush=True)
                    end = next(r[0] for r in rows(run(b)) if r[1] == 91)
                    Path(".local/overhead" + str(s)).write_text(compact(b[: 2 * end]))
            if time.monotonic() - start > limit:
                break
    print(k + len(batch), finished, best)
