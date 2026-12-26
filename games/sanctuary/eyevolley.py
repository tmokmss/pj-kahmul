from eyefront import (
    Path,
    ThreadPoolExecutor,
    fast,
    front,
    json,
    keyboard,
    product,
    rows,
    run,
)

base = front((16488, 2, 2, 16496))


def close(q):
    swap, mask = q
    w = bytearray(base)
    w[2 * 16617 + 1] &= 253
    w[2 * swap + 1] |= 2
    for j in range(7):
        w[2 * (16605 + 3 * j)] = 161 + (mask >> j & 1)
    assert keyboard(w) == w
    return w


def test(q):
    w = close(q)
    r = next(rows(run(w[: 2 * 16630], False)))
    if r[16] != 222 and r[15] != 0:
        return
    a = list(rows(run(w[: 2 * 16631])))
    t = next((p for p in a[16533:] if p[-1].startswith("Running(1000,")), None)
    if not t or t[11] != 12:
        return
    ammo = next(p[14] for p in reversed(a[: t[0] + 1]) if p[11] == 10)
    v = w[: 2 * t[0]] + fast[2 * 16633 :]
    assert keyboard(v) == v
    p = next(rows(run(v, False)))
    return [p[1] != 91, p[2], t[2], -ammo, q, t[:17], p[:17]]


if __name__ == "__main__":
    jobs = list(product(range(16602, 16624, 3), range(128)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not r[0] for r in out), out[:1])
    Path("eyevolley.json").write_text(json.dumps(out) + "\n")
