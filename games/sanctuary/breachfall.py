import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from breachsnake import snake
from run import rows, run


def fall(q):
    i, j, last, d, n = q
    v = bytearray(snake((i, j)))
    for t in range(9360, 9379):
        for k in (2 * t, 2 * t + 1):
            v[k] = (v[k] & 191) + 64 * (t < last)
    for t in range(last, last + n):
        v[2 * t] = (v[2 * t] & 252) | d
    return bytes(v)


def test(q):
    r = next(rows(run(fall(q)[: 2 * 9393], False)))
    if r[11:15] == [10, 3, 0, 26] and re.search(r"\|322,864,184,\d+,2\b", r[-1]):
        return [q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (*q, last, d, n)
        for q in [[9309, 9326], [9311, 9328], [9313, 9329], [9315, 9326], [9322, 9330]]
        for last in range(9360, 9379)
        for d, n in [(1, 0), *((d, n) for d in (0, 2) for n in range(1, 14))]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("breachfall.json").write_text(json.dumps(out) + "\n")
