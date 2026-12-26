from twinburst import (
    Path,
    ThreadPoolExecutor,
    cases,
    json,
    os,
    product,
    rows,
    run,
    shots,
)


def cover(c):
    n, t, h, f, g = c
    b = shots((n, f, g, 4))
    b[9141 * 2 + 1] &= 254
    b[2 * (t + h) + 1] |= 1
    for j in range(t, t + h, 2):
        b[2 * j] |= 128
        b[2 * j + 1] |= 128
    return b


def test(c):
    b = cover(c)
    p = next(rows(run(b[: 2 * 9249], False)))
    h = [
        int(v.split(",")[3])
        for v in p[-1].split("|")
        if v.startswith(("322,368,", "322,336,"))
    ]
    if len(h) == 2:
        return [max(h), sum(h), c, h, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (n, t, h, f, g)
        for n, t, h, f, g in product(
            [54, 213, 45, 46],
            range(9154, 9188, 3),
            [4, 8, 12, 16],
            [9, 13, 17],
            [4, 8, 12],
        )
        if t + h <= cases[n][2][0] + f - 4
    ]
    with ThreadPoolExecutor(7) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] <= 968 for r in out), out[:2])
    Path("twincover-search.json").write_text(json.dumps(out) + "\n")
