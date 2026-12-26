from ledgearcshot import (
    Path,
    ThreadPoolExecutor,
    fast,
    json,
    keyboard,
    product,
    rows,
    run,
)


def reach(q):
    d, j = q
    v = (
        fast[: 2 * 8612]
        + bytes([65, 64]) * d
        + fast[2 * 8612 : 2 * 8831]
        + bytes([1, 0]) * (23 - d)
        + bytes([65, 64]) * (j - 8854)
        + fast[2 * 8899 : 2 * 8902]
        + bytes([193, 192]) * (8915 - j - 3)
        + fast[2 * 8915 :]
    )
    assert keyboard(v) == v and len(v) == len(fast)
    return v


def test(q):
    w = reach(q)
    a = list(rows(run(w[: 2 * 8915])))
    k = q[1] + 3
    p = a[-1]
    return [q, a[k][:11], p[:15]]


if __name__ == "__main__":
    assert reach((0, 8899)) == fast
    jobs = list(product(range(8), range(8892, 8902)))
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(test, jobs))
    ok = [r for r in out if r[1][10] & 8 and r[2][5] < -1400]
    print(len(out), len(ok), sorted(ok, key=lambda r: r[2][3] + r[2][4])[:3])
    Path("shelfreach.json").write_text(json.dumps(out) + "\n")
