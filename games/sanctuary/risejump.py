import json
import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from risegate import rise
from run import rows, run


def jump(c):
    h, d, j, k = c
    b = rise((5424, h, 8))
    for i in range(d, len(b) // 2):
        b[2 * i] = (
            1
            | (64 if i >= j and i != j + k else 0)
            | (128 if i >= j + 14 and i % 2 == 0 else 0)
        )
        b[2 * i + 1] = 2 if i == j + 20 else 0
    return b


def test(c):
    b = jump(c)
    r = next(rows(run(b, False)))
    if "901," in r[-1].split("|")[0]:
        hp = re.findall(r"\|322,3\d\d,184,(\d+),(\d+)", r[-1])
        return r[2], hp, r[7], r[12], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(
        product([7, 8], range(5441, 5454, 2), range(5461, 5480), range(17, 32, 2))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[1][0][1] for z in out), out[:2])
    Path(".local/risejump").write_text(json.dumps(out))
