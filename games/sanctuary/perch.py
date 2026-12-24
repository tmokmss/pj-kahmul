import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from align import Path, compact, encode, rows, run

quick = encode(Path(".local/basejump").read_text())
safe = encode(Path(".local/win7978").read_text())


def test(case):
    t, j, n, m, d = case
    a = quick[: 2 * t] + safe[2 * t : 2 * j] + encode(f"{d}{n} rjf{m} ruf20 df140 .220")
    r = next(rows(run(a, False)))
    if r[1] == 91:
        return r[2], case, r[7], a
    return 9000 + r[15], case, r[0], a


def gen(g):
    return (
        g.randint(11944, 11997),
        g.randint(12003, 12068),
        g.randint(1, 66),
        g.randint(1, 27),
        g.choice(["df", "f", "lf", "rf"]),
    )


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    best = 20000
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, n, 64):
            batch = [gen(g) for _ in range(min(n - i, 64))]
            s, c, h, b = min(pool.map(test, batch))
            if s < best:
                best = s
                print(i, s, c, h, flush=True)
                if s < 7919:
                    z = next(r[0] for r in rows(run(b)) if r[1] == 91)
                    Path(".local/perch-win").write_text(compact(b[: 2 * z]))
            if time.monotonic() - start > limit:
                break
    print(i + len(batch))
