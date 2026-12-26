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


def finish(c):
    n, f, g, d, delay, period = c
    b = shots((n, f, g, d))
    t = cases[n][2][0] + f + g + d + delay
    b[2 * t + 1] |= 2
    for i in range(t + 1, 9253, period):
        b[2 * i] |= 128
        b[2 * i + 1] |= 128
    return b


def test(c):
    b = finish(c)
    p = next(rows(run(b[: 2 * 9250], False)))
    h = [
        int(v.split(",")[3])
        for v in p[-1].split("|")
        if v.startswith(("322,368,", "322,336,"))
    ]
    if len(h) == 2:
        return [max(h), sum(h), c, h, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    old = json.loads(Path("twinburst-search.json").read_text())
    opts = [r[2] for r in old if r[3][1] <= 988][:150]
    jobs = [(*c, t, p) for c, t, p in product(opts, range(1, 8), [2, 4])]
    with ThreadPoolExecutor(7) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] <= 968 for r in out), out[:2])
    Path("twinfinishfire-search.json").write_text(json.dumps(out) + "\n")
