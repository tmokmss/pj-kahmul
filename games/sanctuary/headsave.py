import json
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path

from headfinal import src
from run import rows, run


def save(c):
    b = src.copy()
    for i in range(10169, 10190):
        b[2 * i] = (b[2 * i] & 127) | (128 if i in c else 0)
    return b


def test(c):
    b = save(c)
    r = next(rows(run(b[:20638], False)))
    if r[7]:
        hp = sum(
            max(int(i) - 899, 0) for i in re.findall(r"\|342,\d+,\d+,(\d+),", r[-1])
        )
        if hp <= 10:
            a = next(rows(run(b[:21928], False)))
            return hp, -a[14], r[16], a[11], c


if __name__ == "__main__":
    cases = [
        c
        for c in combinations(range(10169, 10190), 3)
        if c[1] - c[0] >= 4 and c[2] - c[1] >= 4
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:2])
    Path(".local/headsave").write_text(json.dumps(out))
