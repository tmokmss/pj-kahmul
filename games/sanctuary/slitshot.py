import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run

base = encode(Path("lefteight.txt").read_text())


def shoot(c):
    t, k, d = c
    b = bytearray(base[:10040])
    b[2 * t + 1] = 1
    b[2 * (t + k) + 1] = 2
    for i in range(t, t + k):
        b[2 * i] = (b[2 * i] & 127) | (128 if (i - t) % d == 0 else 0)
    return b


def test(c):
    r = next(rows(run(shoot(c), False)))
    match = re.search(r"\|322,864,184,(\d+),(\d+)", r[-1])
    if match:
        return int(match[1]), int(match[2]), r[7], r[3] // 512, r[2], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(product(range(4926, 4976), range(7, 44, 4), [2, 3, 4, 5]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[1] for z in out), out[:2])
    Path(".local/slitshot").write_text(repr(out))
