from centerfall import Path, ThreadPoolExecutor, center, json, record, rows, run


def splice(c):
    *params, gap, join = c
    shot = params[3]
    return center(params)[: 2 * (shot + gap)] + record[2 * join :]


def test(c):
    b = splice(c)
    gain = (len(record) - len(b)) // 2
    p = next(rows(run(b[: 2 * (1388 - gain)], False)))
    if (
        p[7] != 50
        or p[4] < 1300 * 512
        or p[11] != 10
        or p[12] < 2
        or p[13] < 26
        or p[14] < 28
    ):
        return
    return [-gain, c, p[:15]]


if __name__ == "__main__":
    source = json.loads(Path("centerfall-search.json").read_text())
    jobs = [
        params + [gap, join]
        for t, xp, params, _ in source
        if xp <= -15 and t < 800
        for gap in (1, 3, 6, 9)
        for join in (804, 808, 813, 815, 816)
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("centersplice-search.json").write_text(json.dumps(out) + "\n")
