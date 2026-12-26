import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product

from xpfield import Path, early, json, run


def fire(c):
    x, y = c
    b = bytearray(early)
    for i in range(8798, 8851):
        b[2 * i] &= 127
        b[2 * i + 1] &= 127
        if i in (x, y):
            b[2 * i] |= 128
            b[2 * i + 1] |= 128
    return b


def check(c):
    b = fire(c)
    p = next(run.rows(run.run(b[: 2 * 8915], False)))
    hit = re.search(r"\|322,672,200,(\d+),(\d+)", p[-1])
    return [int(hit[1]) if hit else 1001, c, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(check, product(range(8812, 8838), range(8838, 8851))))
    print(len(out), sum(x[0] < 1000 for x in out), out[:1])
    Path("levelgap-search.json").write_text(json.dumps(out) + "\n")
