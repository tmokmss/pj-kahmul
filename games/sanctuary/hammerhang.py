from hammerfloat import (
    Path,
    ThreadPoolExecutor,
    base,
    compact,
    floatshot,
    json,
    keyboard,
    off,
    product,
    rows,
    run,
)


def hang(c):
    i, j, k, n = c
    b = floatshot((i, j, k, 60))
    for h in range(i + 2, j):
        t = h + len(off) // 2
        b[2 * t] |= 64
        b[2 * t + 1] |= 64
    for h in range(n):
        t = 10564 + h * 3
        b[2 * t] |= 64
        b[2 * t + 1] |= 64
        if h + 1 < n:
            for u in (t + 1, t + 2):
                b[2 * u] |= 64
                b[2 * u + 1] |= 64
    return b


def test(c):
    b = hang(c)
    r = next(rows(run(b[:21274], False)))
    if r[7] != 24 or r[16] != 501:
        return
    q = next(p for p in rows(run(b)) if p[16] == 501)
    z = b[: 2 * q[0]] + base[20858:] + bytes(80)
    p = next(rows(run(z, False)))
    return [-p[1], p[2], c, q[:17], p[:17]]


if __name__ == "__main__":
    jobs = [
        (i, j, j + d, n)
        for i, j, d, n in product(
            range(10285, 10300), range(10298, 10312), [1, 2], [0, 3, 6, 10, 15]
        )
        if j >= i + 3
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("hammerhang-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        _, _, c, q, _ = out[0]
        z = hang(c)[: 2 * q[0]] + base[20858:] + bytes(80)
        assert keyboard(z) == z
        end = next(r[0] for r in rows(run(z)) if r[1] == 91)
        Path("hammerhang.txt").write_text(compact(z[: 2 * end]))
