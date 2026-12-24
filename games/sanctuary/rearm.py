import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from summit import Path, compact, encode, keys, rows, run


def test(c):
    swap, jump, n, m, d, k, h = c
    b = bytearray(keys[: 2 * jump])
    b[2 * swap + 1] |= 2
    b += encode(f"rjf{n} {d}{m} ljf{k} {h}72 .220")
    r = next(rows(run(b, False)))
    if r[1] == 91:
        return r[2], c, b


def gen(g):
    return (
        g.randint(11649, 11740),
        g.randint(11873, 11882),
        g.randint(2, 25),
        g.randint(13, 31),
        g.choice(["ruf", "rf", "rdf"]),
        g.randint(1, 10),
        g.choice(["uf", "df", "ruf"]),
    )


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    start = time.monotonic()
    best = 8000
    count = 0
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, n, 64):
            batch = [gen(g) for _ in range(min(64, n - i))]
            if i == 0:
                batch[0] = (11721, 11879, 8, 20, "rdf", 2, "ruf")
            wins = list(filter(None, pool.map(test, batch)))
            count += len(wins)
            if wins and min(wins)[0] < best:
                best, c, b = min(wins)
                stop = next(r[0] for r in rows(run(b)) if r[1] == 91)
                Path(".local/rearm").write_text(compact(b[: 2 * stop]))
                print(i, best, c, flush=True)
            if time.monotonic() - start > limit:
                break
    print(i + len(batch), count)
