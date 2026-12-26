from bendgap import Path, ThreadPoolExecutor, gap, json, keyboard, product, rows, run


def height(q):
    boost, d, t, n, hold = q
    v = gap(((7289, 7516, boost, d), n))
    for i in range(7568, 7582):
        if i == t or 7567 + hold <= i <= t:
            v[2 * i] &= 191
            v[2 * i + 1] &= 191
        else:
            v[2 * i] |= 64
            v[2 * i + 1] |= 64
    assert keyboard(v) == v
    return v


def test(q):
    v = height(q)
    r = next(rows(run(v[: 2 * (8304 - q[3])], False)))
    if r[7] == 40 and r[1] == 82:
        return [q, r[:15], next(rows(run(v, False)))[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            range(7530, 7535), [1, 2], range(7570, 7582), [1, 2], range(1, 15)
        )
        if q[-1] + 7567 <= q[2]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("bendheight.json").write_text(json.dumps(out) + "\n")
