from detachcontact import (
    Path,
    ThreadPoolExecutor,
    compact,
    json,
    move,
    product,
    rows,
    run,
)

base = move((1, 0, -3, -2))


def shots(c):
    a, b, e = c
    v = base.copy()
    for t in range(1446, 1463):
        i = 2 * (7042 + t)
        key = 128 if t in (a, b) else 0
        v[i] = v[i] & 127 | key
        v[i + 1] = v[i + 1] & 127 | key
    for t in range(1454, 1467):
        i = 2 * (7042 + t)
        key = 64 if t < e else 0
        v[i] = v[i] & 191 | key
        v[i + 1] = v[i + 1] & 191 | key
    return v


def test(c):
    b = shots(c)
    r = next(rows(run(b[: 2 * (7042 + 1800)], False)))
    if r[3] < 675 * 512:
        p = next(rows(run(b, False)))
        return [-p[1], p[2], r[:15], c]


if __name__ == "__main__":
    jobs = [
        c
        for c in product(range(1446, 1455), range(1450, 1462), range(1454, 1468))
        if c[1] >= c[0] + 4
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:3])
    Path("detachshots-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("detachshots.txt").write_text(compact(shots(out[0][-1])))
