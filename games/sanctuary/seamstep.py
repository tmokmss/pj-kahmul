import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run
from seamfall import aligned


def step(c):
    w, j, f, k = c
    return (
        aligned[:14890]
        + encode("r") * w
        + encode("rj") * j
        + encode("r") * k
        + encode("rj") * f
        + encode("r60")
    )


def test(c):
    r = next(rows(run(step(c)[:15000], False)))
    if r[3] > 441 * 512 and r[8] == 50:
        return -r[3], r[4], r[5], r[6], c


if __name__ == "__main__":
    cases = list(product(range(9), range(9, 19), range(18, 36), range(1, 3)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/seamstep").write_text(json.dumps(out))
