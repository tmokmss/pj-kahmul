from walkcapsule import (
    Path,
    ThreadPoolExecutor,
    capsule,
    json,
    keyboard,
    product,
    rows,
    run,
)


def drift(q):
    t, n, d = q
    v = bytearray(capsule((0, 0, 2)))
    for i in range(4 * n):
        v[2 * (t + i)] |= d if i < n or i >= 3 * n else 3 - d
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = drift(q)
    r = next(rows(run(v[:3084], False)))
    if r[13] != 41:
        return
    e = next(rows(run(v, False)))
    return [-e[1], e[2], q, r[:15], e[:15]]


if __name__ == "__main__":
    jobs = list(product(range(1425, 1470), range(1, 17), [1, 2]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("walkdrift.json").write_text(json.dumps(out) + "\n")
