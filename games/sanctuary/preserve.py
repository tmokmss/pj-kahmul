import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from align import Path, compact, encode, old, prefix, rows, run


def prepare(c):
    d, n, p, k, l = c
    a = prefix + encode(f"uf{d} ruf{n} uf{p} luf{k} ruf{l} uf620")
    return a[: 2 * 11850] + old[2 * 11861 :]


def test(c):
    a = prepare(c)
    z = next(rows(run(a[: 2 * 12000], False)))
    if not z[7] or z[15] > 960 or z[16] != 421:
        return
    return (z[15], -z[7], c, z[3] // 512, z[4] // 512)


def gen(g):
    d = g.randint(1, 47)
    n = g.randint(105, 163)
    return d, n, g.randint(12, 315), g.randint(7, 83), g.randint(1, 47)


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    top = []
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, n, 64):
            batch = [gen(g) for _ in range(min(64, n - j))]
            top = sorted(top + list(filter(None, pool.map(test, batch))))[:12]
            if top:
                print(j, top[0], flush=True)
                Path(".local/highlife").write_text(compact(prepare(top[0][2])))
            if time.monotonic() - start > limit or top and top[0][0] < 810:
                break
    print(j + len(batch), top[:4])
