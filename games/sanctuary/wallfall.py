from wallwalk import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    rows,
    run,
    walk,
    wall,
)


def fall(q):
    walkkeys, t, n = q
    v = bytearray(walk(walkkeys))
    v[2 * 13253 : 2 * 13254] = bytes([1, 0])
    v[2 * t : 2 * (t + n)] = bytes([72, 64]) * n
    assert keyboard(v) == v
    return bytes(v)


def early_exit(q, v):
    r = next(rows(run(v[: 2 * 13318], False)))
    if r[1] != 85 or r[7] < 22:
        return
    a = list(rows(run(v[: 2 * 13318])))
    k = next(p[0] for p in a if p[1] == 85)
    w = v[: 2 * k] + wall[2 * 13320 :]
    assert keyboard(w) == w
    e = next(rows(run(w, False)))
    return [-e[1], e[2], q, k, e[:17]]


def test(q):
    return early_exit(q, fall(q))


if __name__ == "__main__":
    walks = [r[2] for r in json.loads(Path("wallwalk.json").read_text())]
    jobs = list(product(walks, range(13240, 13253), [1, 3]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("wallfall.json").write_text(json.dumps(out) + "\n")
