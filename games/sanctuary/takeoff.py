import json
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from bounce import Path, encode, keys, rows, run

end = encode(json.loads(Path("descent.json").read_text())["best"][0][-1])[:244]


def test(m):
    a = keys[: 2 * 10494] + encode(m)[:186] + end
    z = next(rows(run(a, False)))
    if not z[7]:
        return
    return (0 if z[16] >= 220 else z[15], -z[7], z[16], m)


def vary(g):
    i = g.randint(1, 78)
    j = g.randint(1, 92 - i)
    d = g.choice(["f", "df", "ruf", "rf", "rdf"])
    return f"rf{i} {d}{j} rf96"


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
    Path("takeoff.json").write_text(
        json.dumps({"count": i + len(batch), "best": best}, indent=2) + "\n"
    )
