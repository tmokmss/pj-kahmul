import json
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from bounce import Path, encode, keys, rows, run, test


def vary(g):
    n = g.randint(14, 26)
    m = g.randint(17, 53)
    a = g.randint(1, 30)
    d = g.choice(["df", "rf", "ruf", "rdf", "f", "uf", "rjf", "djf"])
    return f"ruf{n} p ruf{m} q {d}{a} df120"


if __name__ == "__main__":
    count, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    start = time.monotonic()
    best = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, count, 64):
            batch = [vary(g) for _ in range(min(count - i, 64))]
            best = sorted(best + list(filter(None, pool.map(test, batch))))[:12]
            if time.monotonic() - start > limit or best[0][0] == 0:
                break
    print(i + len(batch), best[:3])
    for r in best:
        if r[0]:
            break
        a = keys[: 2 * 10587] + encode(r[-1])[:244]
        print(next(t[:17] for t in rows(run(a)) if t[0] >= 10587 and t[16] >= 220))
    Path("descent.json").write_text(
        json.dumps({"count": i + len(batch), "best": best}, indent=2) + "\n"
    )
