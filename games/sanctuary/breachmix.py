import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from breachsnake import snake
from run import rows, run


def mix(q):
    i, j, k, d = q
    v = bytearray(snake((i, j)))
    v[2 * k] = (v[2 * k] & 115) | d
    v[2 * k + 1] = (v[2 * k + 1] & 127) | (d & 128)
    return bytes(v)


def test(q):
    r = next(rows(run(mix(q)[:18776], False)))
    if r[11:15] == [10, 3, 0, 26] and re.search(r"\|322,864,184,\d+,2\b", r[-1]):
        return [q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (*q, k, d)
        for q in [[9309, 9326], [9313, 9329], [9315, 9326]]
        for k in [*range(8390, 8501), *range(9070, 9348)]
        for d in (0, 128, 132, 136)
        if snake(q)[2 * k] & 140 != d
    ]
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("breachmix.json").write_text(json.dumps(out) + "\n")
