import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesacarry import launch, offset
from run import rows, run


def release(q):
    swap, gap, end = q
    z = bytearray(launch((8, swap, 4, gap)))
    for i in range(end, 9151):
        for m in (0, 1):
            z[2 * (i + offset) + m] &= 191
    return bytes(z)


def test(q):
    z = release(q)
    a = list(rows(run(z[: 2 * (9174 + offset)]).split("@ 9150 ", 1)[1]))
    hit = next((r[2] for r in a if re.search(r"\|322,864,184,\d+,2\b", r[-1])), 9999)
    return [hit, -max(r[12] * 100 + r[13] for r in a if r[11] == 10), q, a[-1][:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(9109, 9126), range(4, 9), range(9134, 9144)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs))
    print(
        len(out),
        sum(t < 2588 for t, x, q, r in out),
        sum(x <= -300 for t, x, q, r in out),
        out[:1],
        min(out, key=lambda a: a[1]),
    )
    Path("mesarelease-search.json").write_text(json.dumps(out) + "\n")
