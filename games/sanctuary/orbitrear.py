import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run

base = encode(Path("capsulecoast.txt").read_text())


def rear(q):
    start, end, aim, step = q
    z = bytearray(base)
    for i in range(start, end):
        x, y = z[2 * i : 2 * i + 2]
        x = (x & 67) | aim | 128 * ((i - start) % step == 0)
        z[2 * i : 2 * i + 2] = bytes((x, (y & 63) | (x & 192)))
    return bytes(z)


def test(q):
    z = rear(q)
    r = next(rows(run(z[: 2 * 14747], False)))
    if r[16] < 400:
        return
    a = list(rows(run(z[: 2 * 14749]).split("@ 14700 ", 1)[1]))
    p = next(r for r in a if r[16] >= 400)
    return [p[0], q, p[:19]]


if __name__ == "__main__":
    jobs = list(product(range(14709, 14727), range(14727, 14739), [0, 4, 8], [2, 3, 4]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("orbitrear-search.json").write_text(json.dumps(out) + "\n")
