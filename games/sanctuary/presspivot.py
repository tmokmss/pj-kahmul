import itertools

from presslift import Path, ThreadPoolExecutor, best, json, keyboard, product, rows, run

times = [
    i for i in range(12807, 13051) if best[2 * i + 1] & 3 and not 12830 <= i < 12983
]
frames = [
    *range(12807, 12830),
    *range(12983, 12993),
    12995,
    *range(12998, 13027),
    *range(13029, 13051, 3),
]


def pivot(q):
    a, b, c, d = q
    v = bytearray(best)
    for i in a, b:
        v[2 * i + 1] &= 252
    if c != d:
        for i, k in [(c, a), (d, b)]:
            v[2 * i + 1] |= best[2 * k + 1] & 3
    assert keyboard(v) == v
    return v


def test(q):
    v = pivot(q)
    p = next(rows(run(v[: 2 * 13052], False)))
    if p[15] >= 12 or p[7] != 22:
        return
    a = list(rows(run(v[: 2 * 13056])))
    h = next((x for x in a if x[16] == 501 and x[1] == 82), None)
    ammo = next(x[14] for x in reversed(a) if x[11] == 10)
    return [h[2] if h else 9999, -ammo, q, p[:17], h[:17] if h else None]


if __name__ == "__main__":
    jobs = []
    for j, (a, b) in enumerate(itertools.pairwise(times)):
        if a < 12983 <= b:
            continue
        w = [
            i
            for i in frames
            if (times[j - 1] if j else 12806)
            < i
            < (times[j + 2] if j + 2 < len(times) else 13051)
            and (a < 12983) == (i < 12983)
        ]
        jobs.append((a, b, 0, 0))
        jobs.extend(
            (a, b, c, d) for c, d in product(w, w) if c < d and (a, b) != (c, d)
        )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    Path("presspivot.json").write_text(json.dumps(out) + "\n")
    print(len(jobs), len(out), out[:2])
