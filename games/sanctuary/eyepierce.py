from eyeclimb import Path, ThreadPoolExecutor, json, keyboard, paths, product, rows, run


def pierce(q):
    t, shot, d, start, stop = q
    v = bytearray(paths[t])
    o = 3 * (t - 4650)
    for i in range(16881, 16906):
        k = 2 * (i + o)
        b = v[k] & 3
        if i < 16890:
            a = 128 * (i == shot)
            v[k : k + 2] = bytes([b + a + (d if a else 0), a + 2 * (i == 16889)])
        elif start <= i < stop:
            v[k] = v[k] & 243 | 4
    assert keyboard(v) == v
    return v


def test(q):
    v = pierce(q)
    o = 3 * (q[0] - 4650)
    p = next(rows(run(v[: 2 * (16927 + o)], False)))
    if p[7] < 16:
        return
    r = next(rows(run(v[: 2 * (17077 + o)], False)))
    eyes = [x for x in r[-1].split(" |") if x.startswith("342,") and x.endswith(",21")]
    return [r[16] < 400, len(eyes), -r[7], q, p[:17], r[:17], eyes]


if __name__ == "__main__":
    jobs = list(
        product(
            [4645, 4646, 4647],
            range(16881, 16890),
            [0, 4, 8],
            range(16890, 16896),
            [16896, 16904, 16906],
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not r[0] for r in out), out[:1])
    Path("eyepierce.json").write_text(json.dumps(out) + "\n")
