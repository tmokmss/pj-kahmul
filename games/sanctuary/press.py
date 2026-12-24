import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from select_run import compact

source = encode(Path("reverse.txt").read_text())


def test(c):
    i, n = c
    a = source[: 2 * i] + encode(f"uf{n} p us q uf370")
    r = next((r for r in rows(run(a)) if r[16] == 501), None)
    if not r or r[0] >= 7350:
        return
    d = r[0]
    b = a[: 2 * (d + 10)] + encode("uf10") + source[2 * 7388 : 2 * 7790]
    t = next((r[0] for r in rows(run(b)) if r[1] == 85), None)
    if not t:
        return
    b = b[: 2 * t] + source[2 * 7629 :]
    z = next(rows(run(b, False)))
    return t, d, c, z[1], z[2], z[7], b


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    begin = time.monotonic()
    with ThreadPoolExecutor(6) as pool:
        best = 8629
        for j in range(0, n, 36):
            batch = [
                (g.randint(6986, 7000), g.randint(1, 260))
                for _ in range(min(36, n - j))
            ]
            for t, d, c, m, v, h, b in sorted(filter(None, pool.map(test, batch))):
                if m == 91 and v < best:
                    best = v
                    print(j, v, c, d, t, h, flush=True)
                    Path(".local/shot" + str(v)).write_text(compact(b))
            if time.monotonic() - begin > limit:
                break
