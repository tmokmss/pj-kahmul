import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run

base = encode(Path("blastarcjoin.txt").read_text())


def shoot(q):
    f, g, s = q
    z = bytearray(base)
    for i in range(7221, 7245):
        x = (
            1
            + 64 * (i != 7237)
            + 4 * (i < 7237 and i not in (f, g))
            + 128 * (i in (f, g))
        )
        z[2 * i : 2 * i + 2] = bytes((x, (x & 192) + 2 * (i == s) + (i == 7244)))
    return bytes(z)


def test(q):
    z = shoot(q)
    a = rows(run(z[: 2 * 7502]).split("@ 7470 ", 1)[1])
    r = next((r for r in a if re.search(r"\|322,1648,56,\d+,2\b", r[-1])), None)
    if r:
        return [r[2], q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (f, g, f - d)
        for f, g, d in product(range(7229, 7239), range(7233, 7245), range(1, 8))
        if g >= f + 4
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("liftmissiles-search.json").write_text(json.dumps(out) + "\n")
