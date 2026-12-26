import os
import re

from driftbrakecheck import (
    Path,
    ThreadPoolExecutor,
    fast,
    json,
    keyboard,
    product,
    rows,
    run,
)


def fire(q):
    h, i, j = q
    z = bytearray(fast)
    for k in range(9940, 10001):
        for p in range(2):
            z[2 * k + p] = (z[2 * k + p] & 63) + 64 * (k != h) + 128 * (k in (i, j))
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    v = fire(q)
    a = list(rows(run(v[: 2 * 10351]).split("@ 9960 ", 1)[1]))
    hits = [
        next((r[2] for r in a if re.search(rf"\|322,{x},184,\d+,2\b", r[-1])), 9999)
        for x in (368, 336)
    ]
    if max(hits) < 9999:
        return [max(hits), q, hits, a[-1][:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (h, i, i + n)
        for h, i, n in product(range(9955, 9965), range(9956, 9974), range(15, 24))
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), out[:2])
    Path("flareangle-search.json").write_text(json.dumps(out) + "\n")
