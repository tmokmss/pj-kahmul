from twindivefire import (
    Path,
    ThreadPoolExecutor,
    cases,
    early,
    json,
    os,
    product,
    rows,
    run,
)


def shots(c):
    n, f, g, d = c
    t = cases[n][2][0]
    b = early((n, f, g))
    j = 2 * (t + f + g + 4)
    b[j] &= 127
    b[j + 1] &= 127
    j += 2 * (d - 4)
    b[j] |= 128
    b[j + 1] |= 128
    return b


def test(c):
    b = shots(c)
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
    old = json.loads(Path("twindivefire-search.json").read_text())
    opts = list(dict.fromkeys(r[2][0] for r in old if r[3][1] < 1000))[:7]
    jobs = [
        (n, f, k - f, d)
        for n, f, k, d in product(opts, [0, 6, 12], range(14, 30), range(4, 10))
        if k - f >= 4
    ]
    with ThreadPoolExecutor(7) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(opts, len(jobs), len(out), sum(r[0] <= 968 for r in out), out[:2])
    Path("twinburst-search.json").write_text(json.dumps(out) + "\n")
