import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from overlap import Path, compact, route, rows, run, src


def test(c):
    a = route(c)
    i = 5930 + (len(a) - len(src)) // 2
    r = next(rows(run(a[: 2 * i], False)))
    if r[1] != 82 or not r[7] or r[3] // 512 != 454:
        return
    offset = i - r[2] - 1944
    if not 0 <= offset < 60:
        return
    t = r[2] + 1944
    b = a[: 2 * t] + src[2 * 5930 :]
    z = next(rows(run(b, False)))
    return z[1], z[2], z[7], r[7], r[12], t, c


def gen(g):
    return (
        g.randint(1, 6),
        g.randint(2, 3),
        g.randint(24, 49),
        g.randint(5520, 5557),
        g.choice(["lf", "lf", "f", "uf"]),
        g.randint(18, 54),
    )


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    top = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, n, 64):
            batch = [gen(g) for _ in range(min(n - i, 64))]
            top.extend(filter(None, pool.map(test, batch)))
            if any(z[0] == 91 for z in top) or time.monotonic() - start > limit:
                break
    top.sort(key=lambda z: (z[0] != 91, z[1] if z[0] == 91 else -z[1]))
    print(i + len(batch), len(top), top[:4])
    Path(".local/meetup").write_text(repr(top))
    if top and top[0][0] == 91:
        t, c = top[0][-2:]
        Path(".local/meet-win").write_text(compact(route(c)[: 2 * t] + src[2 * 5930 :]))
