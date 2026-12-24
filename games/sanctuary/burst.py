import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from lastpair import Path, compact, encode, keys, rows, run


def make(c):
    i, k, n, j, start = c
    b = bytearray(keys[: 2 * i] + encode(f"lq l{k} lj{n} l lj{j} l115"))
    for t in range(start, len(b) // 2, 2):
        b[2 * t] |= 128
    return bytes(b[: 2 * 6221])


def trial(c):
    a = make(c)
    z = next(rows(run(a, False)))
    if not z[7] or not all(f"|322,{x},184,968,2" in z[-1] for x in (336, 368)):
        return
    t = next(r[0] for r in rows(run(a)) if "|322,336,184,968,2" in r[-1])
    return t, -z[7], c


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    hits = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, n, 64):
            batch = [
                (
                    g.randint(6078, 6094),
                    g.randint(1, 12),
                    g.randint(1, 26),
                    g.randint(15, 50),
                    g.randint(6100, 6132),
                )
                for _ in range(min(n - i, 64))
            ]
            hits.extend(filter(None, pool.map(trial, batch)))
            if time.monotonic() - start > limit:
                break
    print(i + len(batch), len(hits), sorted(hits)[:4])
    if hits:
        Path(".local/burst").write_text(compact(make(min(hits)[-1])))
