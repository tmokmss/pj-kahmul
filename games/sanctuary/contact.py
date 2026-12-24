import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from perch import Path, compact, encode, quick, rows, run


def make(case):
    t, k, n, move, fire = case
    return (quick[: 2 * t] + encode(f"{move}{k} {fire}{n} lf3 df140"))[: 2 * 12028]


def test(c):
    a = make(c)
    r = next(rows(run(a, False)))
    if r[7] and r[3] // 512 in range(250, 273):
        return r[15], -r[7], r[3] // 512, c


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    top = []
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, n, 64):
            batch = [
                (
                    g.randint(11943, 11995),
                    g.randint(1, 20),
                    g.randint(1, 36),
                    g.choice(["lf", "ruf", "rf", "f", "uf", "df"]),
                    g.choice(["f", "lf", "uf", "df"]),
                )
                for _ in range(min(64, n - j))
            ]
            top = sorted(top + list(filter(None, pool.map(test, batch))))[:10]
            if top:
                print(j, top[0], flush=True)
                Path(".local/contact").write_text(compact(make(top[0][-1])))
            if time.monotonic() - start > limit or top and top[0][0] <= 655:
                break
    print(j + len(batch))
