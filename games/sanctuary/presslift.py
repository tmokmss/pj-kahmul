from pressbutecheck import (
    Path,
    ThreadPoolExecutor,
    best,
    json,
    keyboard,
    product,
    rows,
    run,
)


def lift(q):
    i, n, m = q
    v = bytearray(best[: 2 * (i - 1)])
    for t in range(i - 1, i + 2 * n - 1):
        x, y = best[2 * t : 2 * t + 2]
        if t % 2 == 0:
            x |= 4 if m >> ((t - i) // 2) % 4 & 1 else 8
        v.extend([x | 160, y | 144, 0, 0, 0, 8])
    v.extend(best[2 * (i + 2 * n - 1) :])
    assert keyboard(v) == v
    return v


def test(q):
    v = lift(q)
    off = (len(v) - len(best)) // 2
    p = next(rows(run(v[: 2 * (13054 + off)], False)))
    return [p[15], q, p[:17]]


if __name__ == "__main__":
    jobs = [
        (i, n, m)
        for i, n in product(range(12808, 12830, 2), range(1, 6))
        if i + 2 * n <= 12830
        for m in range(2 ** min(n, 4))
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    Path("presslift.json").write_text(json.dumps(out) + "\n")
    print(len(out), out[:2])
