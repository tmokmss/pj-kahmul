from lipcurve import Path, ThreadPoolExecutor, curve, json, keyboard, product, rows, run

base = curve((1, 1435, 8, 1))


def corner(q):
    shoot, b, t, k, d = q
    w = bytearray(base[: 2 * 783])
    for i in range(783, 799):
        y = (2 if i < t else d) if i <= b else 1
        fire = 128 * (i == shoot)
        j = 64 * (i == b or i >= k)
        w += bytes([y | j | fire, j | fire])
    w[-2] |= 32
    w[-1] |= 16
    w += bytes([128, 128]) + base[2 * 800 :]
    assert keyboard(w) == w
    return bytes(w)


def test(q):
    v = corner(q)
    r = next(rows(run(v[: 2 * 823], False)))
    if r[11:14] != [10, 2, 1]:
        return
    p = next(rows(run(v[: 2 * 1548], False))) if r[4] >= 250000 else None
    return [q, r[:15], p[:15] if p else None]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            range(788, 794),
            [791, 792, 793],
            range(783, 794),
            [796, 797, 798],
            [0, 1, 2],
        )
        if q[2] <= q[1] and (q[4] != 2 or q[2] == q[1])
    ]
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        sum(bool(r[2]) for r in out),
        sum(bool(r[2] and r[2][13] == 41) for r in out),
    )
    Path("lipcorner.json").write_text(json.dumps(out) + "\n")
