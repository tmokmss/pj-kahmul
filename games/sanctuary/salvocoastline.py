import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from salvoapproach import base, rows, run


def move(q):
    delay, boost = q
    v = bytearray(base[: 2 * 7405])
    v[2 * 7114 : 2 * (7333 + delay)] = (
        bytes((65, 64)) * delay + base[2 * 7114 : 2 * 7333]
    )
    for k in range(7351, 7365):
        v[2 * k : 2 * k + 2] = bytes((65, 64)) if k >= boost else bytes((1, 0))
    return bytes(v)


def test(q):
    r = next(rows(run(move(q), False)))
    return [r[3], q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(11), range(7351, 7367)))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), out[:1], next((t for t in out if t[2][6] == -1248), None))
    Path("salvocoastline.json").write_text(json.dumps(out) + "\n")
