from paireyefire import Path, ThreadPoolExecutor, change, json, keyboard, rows, run


def extra(q):
    n, skip, start, k = q
    v = bytearray(change((n, skip, start)))
    v[2 * 17861 + 1] &= 253
    v[2 * (17861 + 3 * k) + 1] |= 2
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = extra(q)
    r = next(rows(run(v, False)))
    return [-r[1], r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = [
        [*q, k]
        for m, t, q, _ in json.loads(Path("paireyefire.json").read_text())
        if m == -91 and t <= 5782
        for k in range(1, 5)
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(x[0] == -91 for x in out), out[:1])
    Path("gazespare.json").write_text(json.dumps(out) + "\n")
