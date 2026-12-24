import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from paired import delta, src
from run import Path, encode, rows, run
from select_run import compact


def make(c):
    d, n, w, m = c
    a = prefix + encode(f"uf{d} ruf{n} uf{w} luf{m} uf700")
    return a[: 2 * (11850 - delta)] + src[2 * 11850 :]


def test(c):
    b = make(c)
    z = next(rows(run(b, False)))
    if z[0] < 11944 - delta:
        return
    return z[1], z[2], z[7], z[15], c


if __name__ == "__main__":
    file = sys.argv[1]
    prefix = encode(Path(file).read_text())
    count, limit, seed = map(int, sys.argv[2:])
    g = random.Random(seed)
    start = time.monotonic()
    best = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, count, 64):
            batch = []
            for _ in range(min(count - i, 64)):
                d = g.randint(1, 66)
                n = g.randint(25, 191)
                w = g.randint(1, 236)
                m = g.randint(1, 95)
                batch.append((d, n, w, m))
            best = sorted(
                best + list(filter(None, pool.map(test, batch))),
                key=lambda z: (z[0] != 91, z[3], z[1]),
            )[:8]
            if best:
                print(i, best[0], flush=True)
                Path(".local/returned").write_text(compact(make(best[0][-1])))
            if time.monotonic() - start > limit or best and best[0][0] == 91:
                break
    print(i + len(batch), best[:3])
