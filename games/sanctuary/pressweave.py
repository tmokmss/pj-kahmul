from hallcoastcheck import best
from pressplunge import Path, ThreadPoolExecutor, json, keyboard, product, rows, run


def weave(q):
    i, j, mask = q
    v = bytearray(best[: 2 * (i - 1)])
    for t in range(i - 1, j + 1):
        x, y = best[2 * t : 2 * t + 2]
        if t % 2:
            x = 128 + (4 if mask >> ((t - i) // 2 % 4) & 1 else 8)
        v.extend([x | 160, y | 16 | 128, 0, 0, 0, 8])
    v.extend(best[2 * (j + 1) :])
    assert keyboard(v) == v
    return v


def test(q):
    v = weave(q)
    o = (len(v) - len(best)) // 2
    p = next(rows(run(v[: 2 * (13053 + o)], False)))
    if p[7] < 22 or p[15] >= 10:
        return
    a = list(rows(run(v[: 2 * (13080 + o)])))
    h = next((p for p in a[13000:] if p[16] == 501), None)
    if not h:
        return
    ammo = next(p[14] for p in reversed(a[: h[0]]) if p[11] == 10)
    w = v[: 2 * h[0]] + best[2 * 13057 :]
    r = next(rows(run(w, False)))
    return [r[1] != 91, r[2], h[2], -ammo, q, h[:17], r[:17]]


if __name__ == "__main__":
    jobs = [
        (i, i + 2 * n - 2, m)
        for i, n in product(range(12987, 13022, 2), range(1, 11))
        if i + 2 * n - 2 <= 13021 and not i <= 13014 <= i + 2 * n - 2
        for m in range(2 ** min(4, n))
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not t[0] for t in out), out[:1])
    Path("pressweave.json").write_text(json.dumps(out) + "\n")
