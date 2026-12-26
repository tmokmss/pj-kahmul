from shelfburst import (
    Path,
    ThreadPoolExecutor,
    fast,
    json,
    keyboard,
    os,
    product,
    re,
    rows,
    run,
)


def fire(q):
    j, swap, t, g = q
    v = bytearray(fast)
    for i in range(10823, 10841):
        b = 1 + 64 * (i >= j) + 128 * (i in (t, t + g) or (i < swap and i % 2 == 0))
        v[2 * i : 2 * i + 2] = bytes([b, b - 1 + (i == swap)])
    assert keyboard(v) == v
    return v


def test(q):
    v = fire(q)
    r = next(rows(run(v[: 2 * 11089], False)))
    if not re.search(r"\|322,864,184,\d+,2\b", r[-1]):
        return
    a = list(rows(run(v[: 2 * 11170])))
    p = next(p for p in a[11060:] if re.search(r"\|322,864,184,\d+,2\b", p[-1]))
    s = next(
        (p[2] for p in a[11130:] if re.search(r"\|322,672,200,\d+,2\b", p[-1])), None
    )
    return [p[2], q, s, a[11117][:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert fire((10826, 10827, 10833, 4)) == fast
    jobs = [
        q
        for q in product(
            range(10823, 10830), range(10824, 10833), range(10825, 10834), [4, 5, 6, 7]
        )
        if q[1] < q[2]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        sum(r[3][12] == 3 for r in out),
        sum(bool(r[2]) for r in out),
        out[:2],
    )
    Path("shelffuse.json").write_text(json.dumps(out) + "\n")
