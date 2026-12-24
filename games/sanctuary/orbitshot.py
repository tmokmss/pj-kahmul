import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from align import Path, compact, encode, rows, run

a = encode(Path(".local/highlife").read_text())


def test(c):
    i, n, m, t, d = c
    b = a[: 2 * i] + encode(f"lf{n} f{m} rf{t} lf2 f{d} df128")
    r = next(rows(run(b[: 2 * 12102], False)))
    if r[7] and r[15] < 500:
        return r[15], -r[7], r[3] // 512, c, b


if __name__ == "__main__":
    count, limit, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    best = 1000
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, count, 64):
            batch = [
                (
                    g.randint(11976, 12026),
                    g.randint(1, 7),
                    g.randint(19, 60),
                    g.randint(1, 19),
                    g.randint(1, 30),
                )
                for _ in range(min(64, count - j))
            ]
            results = sorted(filter(None, pool.map(test, batch)))
            if results and results[0][0] < best:
                best, h, x, c, b = results[0]
                print(j, best, h, x, c, flush=True)
                Path(".local/orbitshot").write_text(compact(b))
            if time.monotonic() - start > limit or best < 170:
                break
    print(j + len(batch))
    if best < 170:
        a = encode(Path(".local/orbitshot").read_text())
        full = a[: 2 * 12102] + encode("f40 .240")
        trace = list(rows(run(full)))
        stop = next((r[0] for r in trace if r[1] == 91), None)
        if stop:
            Path(".local/eye-win").write_text(compact(full[: 2 * stop]))
