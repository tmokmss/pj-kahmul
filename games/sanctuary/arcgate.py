import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run
from select_run import compact

base = encode(Path("slitsalvo.txt").read_text())


def arc(c):
    j, h, t = c
    b = bytearray(base[:10960])
    for i in range(5380, 5480):
        b[2 * i] = (
            1 | (64 if j <= i < j + h or i > j + h else 0) | (128 if i == t else 0)
        )
        b[2 * i + 1] = int(i == t - 1)
    return b


def test(c):
    b = arc(c)
    r = next(rows(run(b, False)))
    m = re.search(r"\|322,368,184,(\d+),(\d+)", r[-1])
    if m and int(m[1]) < 1000:
        a = next(rows(run(b[: 2 * (c[2] + 1)], False)))
        return int(m[1]), a[3] // 512, a[4] // 512, a[12], r[7], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(product(range(5381, 5399, 2), [3, 6, 10, 16, 23], range(5397, 5451)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        Counter(z[1] >= 672 for z in out),
        out[:1],
        max(out, key=lambda z: z[1], default=None),
    )
    Path(".local/arcgate").write_text(repr(out))
    if out:
        Path("arcgate.txt").write_text(compact(arc(max(out, key=lambda z: z[1])[-1])))
