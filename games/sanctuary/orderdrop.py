from ordercheck import (
    Path,
    ThreadPoolExecutor,
    best,
    json,
    keyboard,
    product,
    rows,
    run,
)


def drop(q):
    n, a, b = q
    v = bytearray(best[: 2 * 12383] + best[2 * (12383 + n) :])
    for t in range(12378, 12401 - n):
        k = t * 2
        jump = 64 * (a <= t < b)
        v[k] = v[k] & 191 | jump
        v[k + 1] = v[k + 1] & 191 | jump
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = drop(q)
    n = q[0]
    r = next(rows(run(v[: 2 * (12696 - n)], False)))
    if r[3] > 162 * 512 or r[4] != 208 * 512:
        return
    e = next(rows(run(v + bytes(60), False)))
    return [-e[1], e[2], q, r[:15], e[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(1, 6), range(12378, 12389), range(12385, 12397))
        if q[2] > q[1]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("orderdrop.json").write_text(json.dumps(out) + "\n")
