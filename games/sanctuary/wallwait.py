from itertools import product

from wallreserve import Path, ThreadPoolExecutor, json, keyboard, reserve, rows, run


def wait(q):
    start, n, g, d = q
    v = bytearray(reserve([16013]))
    for i in range(start, start + n * g, g):
        v[2 * i] = v[2 * i] & 67 | d
        v[2 * i + 1] |= 128
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = wait(q)
    r = next(rows(run(v[: 2 * 16640], False)))
    if r[15] > 4 or r[7] < 19:
        return
    e = next(rows(run(v, False)))
    return [-e[1], e[2], q, r[:17], e[:17]]


if __name__ == "__main__":
    jobs = list(
        product(range(16018, 16049, 2), range(1, 9), [2, 3, 4], [128, 132, 136])
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("wallwait.json").write_text(json.dumps(out) + "\n")
