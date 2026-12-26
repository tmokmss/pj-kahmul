from shelfglide import (
    Path,
    ThreadPoolExecutor,
    fast,
    glide,
    json,
    keyboard,
    product,
    rows,
    run,
)


def pulse(q):
    hold, travel, n, t = q
    wait = t - 1628 - hold - 1 - travel - 3 * n
    assert wait >= 0
    v = (
        fast[: 2 * 8849]
        + bytes([65, 64]) * hold
        + bytes([1, 0])
        + bytes([65, 64]) * travel
    )
    for i in range(n):
        v += fast[2 * 8612 : 2 * 8831] + bytes([1, 0]) * (wait // n + (i < wait % n))
    assert keyboard(v) == v
    return v


def test(q):
    w = pulse(q) if q[-1] > 1000 else glide(q)
    a = list(rows(run(w + bytes([69, 64]) * 23)))
    if len(a) <= len(w) // 2:
        return
    p = a[len(w) // 2]
    if not p[7] or p[3] > 2025 * 512 or p[4] > 125 * 512:
        return
    if q[-1] > 1000 and p[2] != q[-1]:
        return
    r = next((r for r in a[p[0] :] if r[3] <= 2003 * 512 and r[4] <= 62 * 512), None)
    return [q, p[:15], r[:15] if r else None]


if __name__ == "__main__":
    jobs = [q for _, q, _ in json.loads(Path("shelfglide.json").read_text())]
    jobs.extend(
        q
        for q in product(
            range(16, 23), range(1, 31, 3), range(3, 11), range(1696, 1702)
        )
        if 0 <= q[-1] - 1629 - q[0] - q[1] - 3 * q[2] <= q[2] * 3
    )
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    ok = sorted((p[2], q, p) for q, r, p in out if p)
    print(len(jobs), len(out), len(ok), ok[:2])
    Path("shelfpulse.json").write_text(json.dumps(out) + "\n")
