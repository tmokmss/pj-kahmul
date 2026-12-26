from itertools import product

from trimlimit import Path, ThreadPoolExecutor, compact, json, rows, run, v


def approach(c):
    t, n, k = c
    b = bytearray(
        v[: 2 * 1938] + bytes([2, 0]) + v[2 * 1938 : 2 * (1996 + k)] + v[2 * 2001 :]
    )
    for i in range(t, t + n):
        b[2 * i] = b[2 * i] & 252 | 1
    return b


def test(c):
    b = approach(c)
    r = next(rows(run(b[:3880], False)))
    if not r[-1].startswith("Running(500,"):
        return
    p = next(rows(run(b, False)))
    return [-p[1], p[2], c, r[3] / 512, p[:10]]


if __name__ == "__main__":
    jobs = [
        (t, n, k)
        for t, n, k in product(range(1928, 1939), range(1, 10), range(1, 4))
        if t + n <= 1939
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        sum(r[0] == -91 for r in out),
        out[:3],
        max((r[3] for r in out), default=None),
    )
    Path("curlyedge-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("curlyedge.txt").write_text(compact(approach(out[0][2])))
