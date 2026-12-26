import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlythird import aim, keyboard, offset, rows, run


def extra(q):
    shot, start, n, d = q
    w = aim((shot, 1, 128))
    k = 2 * (offset + start)
    v = bytearray(w[:k])
    for j in range(k, k + n * 2, 2):
        v += bytes([(w[j] & 67) | 160 | d, (w[j + 1] & 67) | 144, 0, 0, 0, 8])
    v += w[k + n * 2 :]
    assert keyboard(v) == v
    return v


def test(q):
    w = extra(q)
    r = next(rows(run(w[: 2 * (17061 + offset + 2 * q[2])], False)))
    if r[16] < 400 or r[2] != 5112:
        return
    e = next(rows(run(w, False)))
    return [-e[1], r[17], q, r[:19], e[:17]]


if __name__ == "__main__":
    jobs = list(
        product([17030, 17046], range(17034, 17058), [1, 2, 3, 4, 5, 7, 9], [0, 4, 8])
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("curlyfourth.json").write_text(json.dumps(out) + "\n")
