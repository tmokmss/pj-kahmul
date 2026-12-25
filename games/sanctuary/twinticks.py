from twinfollow import (
    Path,
    ThreadPoolExecutor,
    chosen,
    follow,
    json,
    os,
    product,
    rows,
    run,
)


def test(c):
    v = follow(c)
    d = (len(chosen) - len(v)) // 2
    p = next(rows(run(v[: 2 * (9410 - d)], False)))
    hp = [
        int(t.split(",")[3])
        for t in p[-1].split("|")
        if t.startswith(("322,336,", "322,368,"))
    ]
    if len(hp) != 2 or max(hp) > 968:
        return
    states = rows(run(v[: 2 * (9410 - d)]).split("@ 9000 ", 1)[1])
    active = {}
    for r in states:
        for tag in r[-1].split("|"):
            if tag.startswith(("322,336,", "322,368,")) and tag.strip().endswith(",2"):
                active.setdefault(tag.split(",")[1], r[:15])
        if len(active) == 2:
            return [r[2], c, active, next(rows(run(v, False)))[:10]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert follow((8976, 8992, 27, 4, 0)) == chosen
    jobs = [
        c
        for c in product(
            range(8967, 8982), range(8982, 9001), range(23, 31), [4, 5], [0, 6, 14]
        )
        if 14 <= c[1] - c[0] <= 18 and c[1] + c[2] + c[3] <= 9023
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] < 3138 for r in out), out[:2])
    Path("twinticks-search.json").write_text(json.dumps(out) + "\n")
