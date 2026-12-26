from eyehover import Path, ThreadPoolExecutor, json, keyboard, paths, product, rows, run


def brief(q):
    t, i, n, a, b = q
    v = bytearray(paths[t])
    o = 3 * (t - 4650)
    for j in range(i, i + n):
        k = 2 * (j + o)
        v[k] &= 191
        v[k + 1] &= 191
    k = 2 * (i + n + o)
    v[k] = v[k] & 240 | 4
    for j in range(a, a + b):
        k = 2 * (j + o)
        v[k] &= 127
        v[k + 1] &= 127
    assert keyboard(v) == v
    return v


def test(q):
    v = brief(q)
    o = 3 * (q[0] - 4650)
    p = next(rows(run(v[: 2 * (16928 + o)], False)))
    if p[7] < 16 or not p[9]:
        return
    r = next(rows(run(v[: 2 * (17077 + o)], False)))
    eyes = [x for x in r[-1].split(" |") if x.startswith("342,") and x.endswith(",21")]
    return [r[16] < 400, -r[7], len(eyes), q, p[:17], r[:17], eyes]


if __name__ == "__main__":
    jobs = [
        (t, i, n, a, b)
        for t, i, n in product([4645, 4646, 4647], range(16907, 16916), range(1, 9))
        for a, b in [
            (16907, 0),
            (16907, 8),
            (16911, 6),
            (16915, 4),
            (16916, 6),
            (16917, 7),
        ]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not r[0] for r in out), out[:1])
    Path("eyebrief.json").write_text(json.dumps(out) + "\n")
