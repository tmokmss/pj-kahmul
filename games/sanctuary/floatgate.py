import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from paired import base, t
from run import Path, encode, rows, run
from select_run import compact


def build(case):
    i, n, m, d = case
    return (
        base[: 2 * i] + encode(f"ljf{n} l ljf{m} lf100")[: 2 * (d - i)] + base[2 * d :]
    )


def test(c):
    a = build(c)
    z = next(rows(run(a[: 2 * t], False)))
    if z[7] <= 45 or z[3] // 512 != 454:
        return
    b = a[: 2 * (z[2] + 1944)] + base[2 * t :]
    r = next(rows(run(b, False)))
    return r[1], r[2], r[7], z[7], z[2], c


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    hits = []
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, n, 64):
            batch = [
                (
                    g.randint(5547, 5566),
                    g.randint(1, 14),
                    g.randint(24, 50),
                    g.randint(5614, 5646),
                )
                for _ in range(min(n - j, 64))
            ]
            hits.extend(filter(None, pool.map(test, batch)))
            if time.monotonic() - start > limit or any(r[0] == 91 for r in hits):
                break
    hits.sort(key=lambda r: (r[0] != 91, r[1] if r[0] == 91 else -r[1]))
    print(j + len(batch), len(hits), hits[:3])
    if hits:
        r = hits[0]
        Path(".local/float").write_text(
            compact(build(r[-1])[: 2 * (r[4] + 1944)] + base[2 * t :])
        )
