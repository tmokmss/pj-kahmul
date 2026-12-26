from presspivot import (
    Path,
    ThreadPoolExecutor,
    best,
    json,
    keyboard,
    pivot,
    product,
    rows,
    run,
)


def floating(q):
    swap, x, y, z = q
    v = pivot((13038, 13044, 13035, 13038)) if swap else bytearray(best)
    for i in range(13002, 13026):
        for j in (2 * i, 2 * i + 1):
            v[j] = v[j] & 191 | (64 if i in (x, y) else 0)
    for i in range(13026, 13035):
        for j in (2 * i, 2 * i + 1):
            v[j] = v[j] & 191 | (64 if i < 13026 + 3 * z else 0)
    assert keyboard(v) == v
    return v


def test(q):
    v = floating(q)
    p = next(rows(run(v[: 2 * 13054], False)))
    if p[16] != 501 or p[7] != 22:
        return
    a = list(rows(run(v[: 2 * 13054])))
    h = next(x for x in a if x[16] == 501 and x[1] == 82)
    ammo = next(x[14] for x in reversed(a[: h[0] + 1]) if x[11] == 10)
    return [h[2], -ammo, q, h[:17]]


if __name__ == "__main__":
    jobs = list(
        product(range(2), range(13005, 13016), range(13016, 13025), range(1, 4))
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    Path("pressfloat.json").write_text(json.dumps(out) + "\n")
    print(len(jobs), len(out), out[:2])
