import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlythird import healed, keyboard, offset, rows, run


def rise(q):
    start, end, right, adjust = q
    v = bytearray(healed)
    for i in range(17034, 17046):
        k = 2 * (i + offset)
        jump = start <= i < end or right <= i
        v[k] = (v[k] & 191) | (64 * jump)
        v[k + 1] = (v[k + 1] & 191) | (64 * jump)
        if start <= i < end:
            v[k] = (v[k] & 243) | 4
        if right <= i:
            v[k] = (v[k] & 240) | 2
    if adjust:
        k = 2 * (offset + adjust)
        v[k] = (v[k] & 243) | 8
    return bytes(v)


def test(q):
    w = rise(q)
    r = next(rows(run(w[: 2 * (17066 + offset)], False)))
    if r[16] < 400 or not r[7]:
        return
    e = next(rows(run(w, False)))
    return [-e[1], r[17], q, r[:19], e[:17]]


if __name__ == "__main__":
    jobs = {}
    for q in product(
        range(17034, 17039),
        range(17036, 17043),
        range(17040, 17046),
        [0, 17032, 17034, 17038, 17040],
    ):
        if q[0] >= q[1] or q[1] >= q[2]:
            continue
        w = rise(q)
        assert keyboard(w) == w
        jobs[w[2 * (17032 + offset) : 2 * (17046 + offset)]] = q
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs.values())))
    print(len(jobs), len(out), out[:1])
    Path("curlyrise.json").write_text(json.dumps(out) + "\n")
