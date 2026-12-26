import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlypulsecheck import new
from run import rows, run


def shaft(q):
    start, hold, left = q
    return (
        new[: 2 * start]
        + bytes([65, 64]) * hold
        + new[2202:2640]
        + bytes([1, 0]) * left
        + new[2694:]
    )


def test(q):
    v = shaft(q)
    i = len(v) - len(new) + 2 * 1545
    r = next(rows(run(v[:i], False)))
    if r[7] and r[13] == 41 and r[4] >= 1200 * 512:
        return [r[2] - r[4] / 1535, q, r[:15]]


if __name__ == "__main__":
    jobs = list(product(range(1071, 1076), range(20, 33), range(22, 35)))
    assert shaft((1074, 27, 27)) == new
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), test((1074, 27, 27)), out[:2])
    Path("curlyshaft.json").write_text(json.dumps(out) + "\n")
