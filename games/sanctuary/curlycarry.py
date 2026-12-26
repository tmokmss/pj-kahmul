import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlydevil import offset
from curlyrange import keyboard, move, rows, run

best = bytes(move((17679, 5, 2, 0))) + bytes(40)


def carry(q):
    i, n, d = q
    v = bytearray(best)
    for j in range(i, i + n):
        u = 2 * (offset + 16623 + 3 * j)
        v[u] = (v[u] & 240) | d
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = carry(q)
    r = next(rows(run(v[: 2 * (16632 + offset)], False)))
    if r[15] > 1192 or r[2] != 4683 or r[16] != 222:
        return
    p = next(rows(run(v, False)))
    return [-p[1], p[2], q, r[:17], p[:17]]


if __name__ == "__main__":
    jobs = {}
    for q in product(range(-25, 1), range(1, 10), [1, 2, 4, 8]):
        if q[0] + q[1] > 1:
            continue
        v = carry(q)
        if v != best:
            jobs[v[2 * (offset + 16548) : 2 * (offset + 16624)]] = q
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs.values())))
    print(len(jobs), len(out), out[:1])
    Path("curlycarry.json").write_text(json.dumps(out) + "\n")
