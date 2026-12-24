import json
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run

prefix = encode(Path("glide.txt").read_text())[:432]


def trial(moves, seed=12345):
    data = prefix + encode(moves)
    for r in rows(run(data, seed=seed)):
        if r[1] == 80 and r[7] > 0 and r[3] <= 70 * 512 and r[4] >= 256 * 512:
            return r[:11]


def generate(g):
    n = g.randint(1, 3)
    i = g.randint(22, 61)
    moves = f"l{i} "
    for k in range(n):
        moves += f"lj{g.randint(1, 22)} "
        if k < n - 1:
            moves += f"l{g.randint(4, 46)} "
    return n, moves + "l82"


if __name__ == "__main__":
    n, seconds, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    best = {}
    counts = [0] * 4
    hits = [0] * 4
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, n, 96):
            batch = [generate(g) for _ in range(min(n - i, 96))]
            for (k, m), r in zip(
                batch, pool.map(trial, [m for k, m in batch]), strict=True
            ):
                counts[k] += 1
                if r:
                    hits[k] += 1
                    if k not in best or r[2] < best[k][0][2]:
                        best[k] = r, m
                        print(k, r, m, flush=True)
            if time.monotonic() - start >= seconds:
                break
    print(counts, hits)
    Path("bounds.json").write_text(
        json.dumps({"counts": counts, "hits": hits, "best": best}, indent=2) + "\n"
    )
