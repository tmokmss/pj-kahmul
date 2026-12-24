import json
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run

keys = encode(Path("slope.txt").read_text())


def test(m):
    data = keys[: 2 * 10587] + encode(m)[:244]
    r = next(rows(run(data, False)))
    if r[0] != 10709 or not r[7]:
        return
    return (0 if r[16] >= 220 else r[15], -r[7], r[16], r[14], m)


def moves(g):
    start = g.randint(1, 70)
    mid = g.randint(3, 52)
    d = g.choice(["ruf", "rf", "uf", "f"])
    e = g.choice(["ruf", "rf", "uf", "f", "df"])
    return f"ruf{start} p {d}{mid} q {e}128"


if __name__ == "__main__":
    count, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    start = time.monotonic()
    best = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, count, 64):
            batch = [moves(g) for _ in range(min(count - i, 64))]
            best = sorted(best + list(filter(None, pool.map(test, batch))))[:10]
            if time.monotonic() - start > limit:
                break
    print(i + len(batch), best[:2])
    Path("bounce.json").write_text(
        json.dumps({"count": i + len(batch), "best": best}, indent=2) + "\n"
    )
