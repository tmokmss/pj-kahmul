from lipgem import Path, ThreadPoolExecutor, bases, json, keyboard, product, rows, run


def curve(q):
    k, t, n, d = q
    w = bytearray(bases[k])
    for i in range(t, t + 4 * n):
        w[2 * i] |= d if i < t + n or i >= t + 3 * n else 3 - d
    assert keyboard(w) == w
    return bytes(w)


def test(q):
    v = curve(q)
    r = next(rows(run(v[: 2 * 1548], False)))
    if not r[7] or r[13] != 41:
        return
    return [q, r[:15], next(rows(run(v, False)))[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(2), range(1410, 1468), range(1, 15), [1, 2])
        if q[1] + q[2] * 4 >= 1445
    ]
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[-1][1] == 91 for r in out), out[:1])
    Path("lipcurve.json").write_text(json.dumps(out) + "\n")
