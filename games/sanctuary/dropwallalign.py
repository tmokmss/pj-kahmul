from orderdrop import Path, ThreadPoolExecutor, drop, json, keyboard, product, rows, run


def align(q):
    n, a, b, t, u = q
    v = bytearray(drop((n, a, b)))
    for i in [t, u]:
        v[2 * (i - n)] ^= 2
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = align(q)
    e = next(rows(run(v, False)))
    return [-e[1], e[2], q, e[:15]]


if __name__ == "__main__":
    starts = [
        q
        for _, _, q, p, r in json.loads(Path("orderdrop.json").read_text())
        if q[0] >= 2
    ]
    jobs = [
        (*q, t, u) for q, t, u in product(starts, range(12687, 12693), [12693, 12694])
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(t[0] == -91 for t in out), out[:1])
    Path("dropwallalign.json").write_text(json.dumps(out) + "\n")
