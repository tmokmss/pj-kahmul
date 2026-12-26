from bendgap import Path, ThreadPoolExecutor, gap, json, keyboard, product, rows, run


def shoot(q):
    a, n, i = q
    v = gap((a, n))
    if i:
        v[2 * i] |= 128
        v[2 * i + 1] |= 128
    assert keyboard(v) == v
    return v


def test(q):
    v = shoot(q)
    r = next(rows(run(v[: 2 * (8304 - q[1])], False)))
    if r[1] == 82 and r[7] == 40:
        return [q, r[:15], next(rows(run(v, False)))[:17]]


if __name__ == "__main__":
    groups = {}
    for q, p in json.loads(Path("bendledge.json").read_text()):
        if p[3] >= 1185600 and p[4] == 81072:
            groups.setdefault(p[3], q)
    jobs = [
        (q, n, i)
        for q, n in product(groups.values(), [1, 2])
        for i in [*range(7266, 7283), *range(7508, 7539)]
        if i >= q[0] + 219 or i < 7283
    ]
    print(len(jobs), groups, flush=True)
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    ok = [r for r in out if r[2][1] == 91]
    print(len(out), len(ok), ok[:2], out[:1])
    Path("bendrock.json").write_text(json.dumps(out) + "\n")
