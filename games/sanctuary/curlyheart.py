import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlydevil import change, keyboard, offset, rows, run


def fire(q):
    first, i, j, d = q
    v = bytearray(change(first))
    for t in range(i, j):
        k = 2 * (offset + t)
        v[k] = (v[k] & 64) | d
        v[k + 1] = (v[k + 1] & 127) | (d & 128)
    return bytes(v)


def test(q):
    v = fire(q)
    r = next(rows(run(v[: 2 * (offset + 16914)], False)))
    if not r[9] or r[7] < 16:
        return
    p = next(rows(run(v[: 2 * (17061 + offset)], False)))
    return [-r[7], -p[16], q, r[:15], p[:19]]


if __name__ == "__main__":
    jobs = {}
    for q in product(
        [(16897, 0), (16899, 128), (16900, 0)],
        range(16900, 16907),
        range(16901, 16910),
        [0, 128, 129, 130, 132, 136],
    ):
        if q[1] >= q[2]:
            continue
        v = fire(q)
        assert keyboard(v) == v
        jobs[v[2 * (16897 + offset) : 2 * (16910 + offset)]] = q
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs.values())))
    print(len(jobs), len(out), sum(x[0] <= -18 for x in out), out[:1])
    Path("curlyheart.json").write_text(json.dumps(out) + "\n")
