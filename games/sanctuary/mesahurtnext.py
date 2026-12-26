import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurtfire import fire
from run import rows, run

base = fire(([9314, 9326, 0], 9339, 4, 3))


def launch(q):
    jump, delay, shoot, gap = q
    v = bytearray(base)
    for i in range(9364, 9448):
        f = 128 * (i in (shoot, shoot + gap))
        j = 64 * (i == jump or i >= jump + delay)
        v[2 * i] = 1 | j | f
        v[2 * i + 1] = j | f
    return bytes(v)


def test(q):
    v = launch(q)
    r = next(rows(run(v[:18926], False)))
    m = re.search(r"\|322,672,200,(\d+),(\d+)", r[-1])
    if not m:
        return
    return [int(m[1]), r[3], q, r[:15]]


if __name__ == "__main__":
    jobs = list(
        product(range(9375, 9392, 2), [2, 4, 7], range(9382, 9422, 2), [4, 6, 8])
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] <= 968 for t in out), out[:1])
    Path("mesahurtnext.json").write_text(json.dumps(out) + "\n")
