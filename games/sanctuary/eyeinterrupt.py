from eyeclimb import Path, ThreadPoolExecutor, json, keyboard, paths, product, rows, run


def interrupt(q):
    t, i, n, d = q
    v = paths[t]
    j = 2 * (i + 3 * (t - 4650))
    b = bytearray()
    for k in range(n):
        a, h = v[j + 2 * k : j + 2 * k + 2]
        if d == 0 or k % 3 != d - 1:
            a = a & 67 | 4
        b.extend([a | 160, h | 144, 0, 0, 0, 8])
    w = v[:j] + b + v[j + 2 * n :]
    assert keyboard(w) == w
    return w


def test(q):
    v = interrupt(q)
    o = 3 * (q[0] - 4650) + 2 * q[2]
    p = next(rows(run(v[: 2 * (16927 + o)], False)))
    if p[7] < 16:
        return
    r = next(rows(run(v[: 2 * (17077 + o)], False)))
    eyes = [x for x in r[-1].split(" |") if x.startswith("342,") and x.endswith(",21")]
    return [r[16] < 400, len(eyes), -r[7], q, p[:17], r[:17], eyes]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            [4645, 4646, 4647], range(16896, 16919), range(1, 14), range(4)
        )
        if sum(q[1:3]) <= 16920
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not r[0] for r in out), out[:1])
    Path("eyeinterrupt.json").write_text(json.dumps(out) + "\n")
