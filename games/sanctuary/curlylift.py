import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlythird import aim, keyboard, offset, rows, run


def lift(q):
    start, end, shot, step = q
    v = bytearray(aim((shot, 1, 128)))
    for i in range(17034, 17042):
        k = 2 * (i + offset)
        jump = start <= i < end
        v[k] = (v[k] & 191) | (64 * jump)
        v[k + 1] = (v[k + 1] & 191) | (64 * jump)
        if jump:
            v[k] = (v[k] & 243) | 4
    if step:
        k = 2 * (offset + step)
        v[k] = (v[k] & 252) | 2
    return bytes(v)


def test(q):
    w = lift(q)
    r = next(rows(run(w[: 2 * (17066 + offset)], False)))
    if r[16] < 400 or not r[7]:
        return
    e = next(rows(run(w, False)))
    return [-e[1], r[17], q, r[:19], e[:17]]


if __name__ == "__main__":
    jobs = {}
    for q in product(
        range(17034, 17039),
        range(17035, 17042),
        [17020, 17030, 17040, 17046],
        [0, *range(17030, 17044)],
    ):
        if q[0] >= q[1]:
            continue
        w = lift(q)
        assert keyboard(w) == w
        jobs[w[2 * (17020 + offset) : 2 * (17047 + offset)]] = q
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs.values())))
    print(len(jobs), len(out), out[:1])
    Path("curlylift.json").write_text(json.dumps(out) + "\n")
