from shelffuse import (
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


def early(q):
    a, b, j = q
    v = bytearray(fast)
    for t in range(10803, 10841):
        if 10813 <= t <= 10814:
            continue
        fire = t in (a, b) or (t < a - 1 and v[2 * t] & 128)
        v[2 * t] = (v[2 * t] & 63) + 64 * (t >= j) + 128 * bool(fire)
        v[2 * t + 1] = (
            (v[2 * t + 1] & 60)
            + (v[2 * t] & 192)
            + (t in (a - 1, 10827))
            + 2 * (t == min(10822, b))
        )
    assert keyboard(v) == v
    return v


def test(q):
    v = early(q)
    p = next(rows(run(v[: 2 * 11089], False)))
    m = re.search(r"\|322,864,184,(\d+),(\d+)\b", p[-1])
    if not m:
        return
    return [int(m[1]), q, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(
            [*range(10804, 10813), *range(10816, 10823)],
            [10809, 10810, 10811, 10812, *range(10815, 10823), *range(10828, 10834)],
            range(10823, 10829),
        )
        if q[1] - q[0] >= 4 and q[0] != 10815
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] < 1000 for r in out), out[:2])
    Path("shelfearly.json").write_text(
        json.dumps([r for r in out if r[0] < 1000]) + "\n"
    )
