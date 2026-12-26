from pairfinishcheck import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    pair,
    product,
    rows,
    run,
)


def burst(q):
    i, n, mask = q
    v = bytearray(pair[: 2 * i])
    for j in range(n):
        direction = 1 if mask >> (j % 3) & 1 else 2
        v += bytes([224 | direction, 208, 0, 0, 0, 8])
    v += pair[2 * (i + n) :]
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = burst(q)
    k = 2 * q[1]
    r = next(rows(run(v[: 2 * (17126 + k)], False)))
    if r[16] < 400 or r[2] != 5105:
        return
    a = list(rows(run(v)))
    p = next(t for t in a if t[1] == 87 and t[16] == 400)
    return [p[2], q, p[:19], a[-1][:19]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(17109, 17120), range(1, 12), range(8))
        if q[0] + q[1] <= 17122 and q[2] < 2 ** q[1]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[3][1] == 91 for t in out), out[:1])
    Path("paireye.json").write_text(json.dumps(out) + "\n")
