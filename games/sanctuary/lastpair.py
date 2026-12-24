import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from lower import Path, encode, rows, run
from select_run import compact

keys = encode(Path("rearm.txt").read_text())


def make(c):
    i, n, k, m, d = c
    return (keys[: 2 * i] + encode(f"lq lf{n} ljf{k} l ljf{m} {d}100"))[: 2 * 6155]


def test(c):
    b = make(c)
    r = next(rows(run(b, False)))
    if r[7] and all(f"|322,{x},184,968,2" in r[-1] for x in (336, 368)):
        first = next(z[0] for z in rows(run(b)) if "|322,336,184,968,2" in z[-1])
        return first, -r[7], c


def gen(g):
    return (
        g.randint(6077, 6096),
        g.randint(1, 10),
        g.randint(6, 26),
        g.randint(8, 42),
        g.choice(["lf", "f", "uf", "ljf"]),
    )


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    start = time.monotonic()
    hits = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, n, 64):
            batch = [gen(g) for _ in range(min(n - i, 64))]
            hits.extend(filter(None, pool.map(test, batch)))
            if time.monotonic() - start > limit:
                break
    print(i + len(batch), len(hits), sorted(hits)[:3])
    if hits:
        Path(".local/lastpair").write_text(compact(make(min(hits)[-1])))
