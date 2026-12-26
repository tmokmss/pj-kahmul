import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlydevil import change, keyboard, offset, rows, run

base = change((16897, 0))


def edit(q):
    i, n, d = q
    v = bytearray(base)
    for j in range(i, i + n):
        k = 2 * (offset + j)
        v[k] = (v[k] & 115) | d
        v[k + 1] = (v[k + 1] & 127) | (d & 128)
    return bytes(v)


def test(q):
    v = edit(q)
    r = next(rows(run(v[: 2 * (offset + 16914)], False)))
    if not r[9] or r[7] < 18:
        return
    p = next(rows(run(v[: 2 * (offset + 17061)], False)))
    return [-p[16], -p[7], q, r[:15], p[:19]]


if __name__ == "__main__":
    jobs = {}
    for q in product(range(16629, 16870, 3), [1, 6, 15, 30], [0, 128, 132, 136]):
        if q[0] + q[1] > 16885:
            continue
        v = edit(q)
        assert keyboard(v) == v
        if v != base:
            jobs[v[2 * (16629 + offset) : 2 * (16885 + offset)]] = q
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs.values())))
    print(len(jobs), len(out), out[:1])
    Path("curlyspawn.json").write_text(json.dumps(out) + "\n")
