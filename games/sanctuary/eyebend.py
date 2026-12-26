from eyebrief import Path, ThreadPoolExecutor, json, keyboard, paths, product, rows, run


def bend(q):
    t, i, j, n, d = q
    v = bytearray(paths[t])
    o = 3 * (t - 4650)
    for z in range(i, j + n + 2):
        k = 2 * (z + o)
        jump = 64 * (z not in (j - 1, j + n))
        aim = 1 if j <= z < j + n else 4
        shot = v[k] & 128 if d or z < j - 1 else 0
        v[k : k + 2] = bytes([jump + aim + shot, jump + shot + (v[k + 1] & 3)])
    assert keyboard(v) == v
    return v


def test(q):
    v = bend(q)
    o = 3 * (q[0] - 4650)
    p = next(rows(run(v[: 2 * (16928 + o)], False)))
    if p[7] < 16 or not p[9]:
        return
    r = next(rows(run(v[: 2 * (17077 + o)], False)))
    eyes = [x for x in r[-1].split(" |") if x.startswith("342,") and x.endswith(",21")]
    return [r[16] < 400, len(eyes), -r[7], q, p[:17], r[:17], eyes]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            [4645, 4646, 4647],
            range(16901, 16908),
            range(16908, 16917),
            range(1, 8),
            [0, 1],
        )
        if q[2] - q[1] >= 3 and q[2] + q[3] <= 16920
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not r[0] for r in out), out[:1])
    Path("eyebend.json").write_text(json.dumps(out) + "\n")
