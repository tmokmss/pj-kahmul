import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlythird import aim, offset, rows, run


def turn(q):
    start, end, right, d, shot = q
    v = bytearray(aim((shot, 1, 128)))
    for i in range(17034, 17043):
        k = 2 * (i + offset)
        jump = start <= i < end or right <= i
        v[k] = (v[k] & 191) | (64 * jump)
        v[k + 1] = (v[k + 1] & 191) | (64 * jump)
        if i == start:
            v[k] = (v[k] & 240) | 4
        if i >= right:
            v[k] = (v[k] & 240) | 2
        elif i > start and d:
            v[k] = (v[k] & 252) | d
    return bytes(v)


def test(q):
    w = turn(q)
    r = next(rows(run(w[: 2 * (17061 + offset)], False)))
    if r[16] < 400 or not r[7]:
        return
    e = next(rows(run(w, False)))
    return [-e[1], r[17], q, r[:19], e[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            range(17034, 17038),
            range(17035, 17042),
            range(17037, 17043),
            [0, 1, 2],
            [17030, 17040, 17020],
        )
        if q[0] < q[1] < q[2]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("curlyturn.json").write_text(json.dumps(out) + "\n")
