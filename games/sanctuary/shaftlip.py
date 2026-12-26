from exitfastcheck import (
    Path,
    ThreadPoolExecutor,
    fast,
    json,
    keyboard,
    product,
    rows,
    run,
)


def lip(q):
    stop, t, d = q
    w = fast[: 2 * 736] + bytes([66, 64]) * (stop - 736) + bytes([d, 0]) * (t - stop)
    if stop == t:
        w = w[:-2] + bytes([98, 80, 128, 128])
    w += fast[2 * 746 :]
    assert keyboard(w) == w
    return w


def test(q):
    w = lip(q)
    o = (len(w) - len(fast)) // 2
    a = list(rows(run(w[: 2 * (825 + o)])))
    r = a[-1]
    if r[7] and r[11:14] == [10, 2, 1]:
        z = next(rows(run(w[: 2 * (1550 + o)], False)))
        end = next(rows(run(w, False))) if z[7] and z[13] == 41 else None
        return [q, a[762 + o][:15], r[:15], z[:15], end[:17] if end else None]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(736, 746), range(737, 747), range(3))
        if q[0] <= q[1] and (q[0] != q[1] or q[2] == 2)
    ]
    assert lip((742, 746, 2)) == fast
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), [r[0] for r in out if r[-1] and r[-1][1] == 91][:10])
    Path("shaftlip.json").write_text(json.dumps(out) + "\n")
    from select_run import compact

    for name, q in [("lipstep", (742, 745, 2)), ("lipend", (743, 744, 2))]:
        v = lip(q)
        assert next(rows(run(v, False)))[1:3] == [91, 5768 + q[1] - 746]
        Path(name + ".txt").write_text(compact(v))
