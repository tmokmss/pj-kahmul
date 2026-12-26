from eyevolley import (
    Path,
    ThreadPoolExecutor,
    close,
    fast,
    json,
    keyboard,
    product,
    rows,
    run,
)

paths = {}
for _, _, t, ammo, q, p, _ in json.loads(Path("eyevolley.json").read_text()):
    if ammo == -10 and t not in paths:
        paths[t] = close(q)[: 2 * p[0]] + fast[33266:]


def climb(q):
    t, start, n, d = q
    v = bytearray(paths[t])
    for i in range(start, start + n):
        k = 2 * (i + 3 * (t - 4650))
        if d == -1:
            v[k] &= 127
            v[k + 1] &= 127
        else:
            v[k] = v[k] & 243 | d
    assert keyboard(v) == v
    return v


def test(q):
    v = climb(q)
    o = 3 * (q[0] - 4650)
    p = next(rows(run(v[: 2 * (16926 + o)], False)))
    if p[7] < 16 or p[9] == 0:
        return
    r = next(rows(run(v, False)))
    return [r[1] != 91, -r[2], q, p[:16], r[:17]]


if __name__ == "__main__":
    jobs = list(product(paths, range(16889, 16921, 2), [1, 3, 5, 7, 9], [-1, 0, 4, 8]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not r[0] for r in out), out[:1])
    Path("eyeclimb.json").write_text(json.dumps(out) + "\n")
