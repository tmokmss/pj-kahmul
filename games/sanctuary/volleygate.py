import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from volleyfinishcheck import fast, keyboard, rows, run


def fire(q):
    i, j, h = q
    v = bytearray(fast[: 2 * 11723])
    for t in range(11666, 11723):
        m = 1 + 64 * (t != h) + 128 * (t in (i, j))
        v[2 * t : 2 * t + 2] = bytes([m, m - 1])
    assert keyboard(v) == v
    return v


def test(q):
    v = fire(q)
    r = next(rows(run(v, False)))
    hp = [int(re.search(rf"\|322,{x},184,(\d+),", r[-1])[1]) for x in (336, 368)]
    if hp[0] == 1000:
        return
    return [max(hp), sum(hp), q, hp, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (i, i + d, h)
        for i, d, h in product(range(11667, 11691), range(4, 23), range(11669, 11674))
        if i != h
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("volleygate.json").write_text(json.dumps(out) + "\n")
