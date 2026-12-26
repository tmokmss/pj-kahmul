import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlyeyeburst import burst, keyboard, offset, rows, run


def pair(q):
    i, j, d = q
    w = burst((i, 1, 4))
    k = 2 * (j + offset + 2)
    w[k : k + 2] = bytes([(w[k] & 67) | 160 | d, (w[k + 1] & 67) | 144, 0, 0, 0, 8])
    assert keyboard(w) == w
    return w


def test(q):
    w = pair(q)
    r = next(rows(run(w[: 2 * (17061 + offset + 4)], False)))
    if r[16] < 400 or r[2] != 5112:
        return
    p = next(rows(run(w, False)))
    return [-p[1], r[17], q, r[:19], p[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(16998, 17008), range(17005, 17034), [0, 4, 8])
        if q[0] < q[1]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("curlyeyepair.json").write_text(json.dumps(out) + "\n")
