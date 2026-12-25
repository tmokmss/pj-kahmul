import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from slitshot import base


def late(c):
    t, d, s = c
    b = bytearray(base[:10090])
    for i in range(t, 5045):
        b[2 * i + 1] = int(i == t)
        b[2 * i] = (b[2 * i] & 127) | (
            128 if i >= t + s and (i - t - s) % d == 0 else 0
        )
    return b


def test(c):
    r = next(rows(run(late(c), False)))
    m = re.search(r"\|322,864,184,(\d+),(\d+)", r[-1])
    if m:
        return int(m[1]), int(m[2]), r[11], r[12], r[14], r[7], r[2], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(product(range(4976, 5025), range(2, 8), range(6)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), Counter(z[1:4] for z in out), out[:1])
    Path(".local/slitlate").write_text(repr(out))
