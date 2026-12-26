import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesacross import encode, enter, keyboard, prefix, record, rows, run


def route(d):
    return encode(prefix) + encode(d[-1]) + enter(record, d[2])


def shoot(z, start, q):
    first, gap = q
    v = bytearray(z)
    for i in range(start - 6, start + 40):
        a = 2 * i
        shot = i in (start + first, start + first + gap)
        v[a] = (v[a] & 127) + 128 * shot
        v[a + 1] = (
            (v[a + 1] & 124) + 128 * shot + (i == start - 6) + 2 * (i == start + 39)
        )
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    z = shoot(src, 7408, q)
    a = list(rows(run(z[: 2 * 7510], seed=301042).split("@ 7400 ", 1)[1]))
    t = next(
        (r[2] - entry[2][2] for r in a if re.search(r"\|322,672,200,\d+,2\b", r[-1])),
        9999,
    )
    return [t, q, a[-1][:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    entry = next(
        d for d in json.loads(Path("mesacross.json").read_text()) if d[0] == 301042
    )
    src = route(entry)
    jobs = list(product(range(-2, 24), range(4, 13)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(t < 1313 for t, q, r in out), out[:1])
    Path("mesalate-search.json").write_text(json.dumps(out) + "\n")
