import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from paired_check import Path, encode, keys, rows, run
from select_run import compact


def trial(c):
    shift, jump, n, m, d, k, h = c
    b = bytearray(keys[: 2 * jump])
    if shift:
        b[2 * (11808 + min(0, shift))] ^= 2
    b += encode(f"rjf{n} {d}{m} ljf{k} {h}72 .220")
    z = next(rows(run(b, False)))
    if z[1] == 91:
        return z[2], c, b


def gen(g):
    return (
        g.choice([-1, 0, 1]),
        g.randint(11866, 11887),
        g.randint(7, 36),
        g.randint(8, 30),
        g.choice(["ruf", "rf", "rdf", "ruf"]),
        g.randint(1, 14),
        g.choice(["uf", "df", "f", "ruf"]),
    )


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    best = 8000
    count = 0
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, n, 64):
            batch = [gen(g) for _ in range(min(n - i, 64))]
            wins = list(filter(None, pool.map(trial, batch)))
            count += len(wins)
            if wins and min(wins)[0] < best:
                best, c, b = min(wins)
                stop = next(r[0] for r in rows(run(b)) if r[1] == 91)
                Path(".local/summit").write_text(compact(b[: 2 * stop]))
                print(i, best, c, flush=True)
            if time.monotonic() - start > limit:
                break
    print(i + len(batch), count)
