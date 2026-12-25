import json
import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run

base = encode(Path("carryfinal.txt").read_text())


def rise(c):
    t, h, d = c
    b = bytearray(base[:10840] + encode(f"lj{t - 5420} l uj{h} l lj90"))
    for k in range(t + h + d, len(b) // 2, 2):
        b[2 * k] |= 128
    return b


def test(c):
    b = rise(c)
    r = next(rows(run(b[:10968], False)))
    m = re.search(r"\|322,368,184,(\d+),(\d+)", r[-1])
    return int(m[1]), r[2], r[3] // 512, r[4] // 512, r[7], r[14], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(product(range(5421, 5439), range(6, 14), range(-4, 10)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(Counter(z[0] for z in out), out[:3], min(out, key=lambda z: z[1]))
    Path(".local/risegate").write_text(json.dumps(out))
