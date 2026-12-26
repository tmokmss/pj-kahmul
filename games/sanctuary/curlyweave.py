import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlycarry import best, keyboard, rows, run
from curlyimpact import k


def weave(q):
    start, gap, period, count = q
    v = bytearray(best)
    for m in range(count):
        for i, d in [(start + m * period, 2), (start + m * period + gap, 1)]:
            v[2 * (k + 17700 + 3 * i) + 1] |= d
    assert keyboard(v) == v
    return v


def test(q):
    w = weave(q)
    r = next(rows(run(w[: 2 * (k + 17804)], False)))
    if r[15] >= 8:
        return
    e = next(rows(run(w, False)))
    return [e[2], q, r[:17], e[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(24), range(1, 4), [4, 5, 6], range(1, 6))
        if q[0] + q[1] + q[2] * (q[3] - 1) < 25 and (q[3] > 1 or q[2] == 4)
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("curlyweave.json").write_text(json.dumps(out) + "\n")
