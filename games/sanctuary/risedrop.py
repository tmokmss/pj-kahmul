import json
import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from risejump import jump
from run import rows, run


def drop(c):
    _, d, j, _ = c
    b = jump(c)
    for i in range(d + 1, j - 1):
        b[2 * i] = 72
    return b


def test(c):
    b = drop(c)
    r = next(rows(run(b, False)))
    if "901," in r[-1].split("|")[0]:
        hp = re.findall(r"\|322,3\d\d,184,(\d+),(\d+)", r[-1])
        return r[2], hp, r[7], r[12], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(
        product([7, 8], range(5441, 5452), range(5454, 5473), [26, 28, 30, 32, 34])
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[1][0][1] for z in out), out[:2])
    Path(".local/risedrop").write_text(json.dumps(out))
