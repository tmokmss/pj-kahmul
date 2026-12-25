from twinpulse import Path, ThreadPoolExecutor, json, os, product, rows, run, volley


def adjust(c):
    k, i, g, cut, t, d = c
    b = volley((k, i, g, 2, t))
    for j in range(9021, cut):
        for z in (2 * j, 2 * j + 1):
            b[z] = b[z] & 191 | 64 * (j % 2 == 0)
    for j in (t + 4, t + d):
        for z in (2 * j, 2 * j + 1):
            b[z] = b[z] & 127 | 128 * (j == t + d)
    return b


def test(c):
    b = adjust(c)
    p = next(rows(run(b[: 2 * 9095], False)))
    a = [
        int(v.split(",")[3])
        for v in p[-1].split("|")
        if v.startswith(("322,368,", "322,336,"))
    ]
    if max(a) > 968:
        return
    ps = rows(run(b[: 2 * 9096]).split("@ 9040 ", 1)[1])
    r = next(
        p
        for p in ps
        if sum(
            v.strip().endswith(",2") and v.startswith(("322,368,", "322,336,"))
            for v in p[-1].split("|")
        )
        == 2
    )
    return [r[2], c, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(
            [6, 13, 19],
            [6, 8],
            [4, 6],
            range(9021, 9049, 3),
            range(9047, 9059, 2),
            [4, 5, 7],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:3])
    Path("twinheight-search.json").write_text(json.dumps(out) + "\n")
