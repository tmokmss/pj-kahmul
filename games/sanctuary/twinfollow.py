from twinarc import Path, ThreadPoolExecutor, arc, chosen, json, os, product, rows, run


def follow(c):
    _, j, h, g, _ = c
    return arc(c)[: 2 * (j + h + g + 1)] + chosen[2 * 9024 :]


def test(c):
    v = follow(c)
    d = (len(chosen) - len(v)) // 2
    p = next(rows(run(v[: 2 * (9386 - d)], False)))
    hp = [
        int(t.split(",")[3])
        for t in p[-1].split("|")
        if t.startswith(("322,336,", "322,368,"))
    ]
    if len(hp) != 2 or max(hp) > 968 or p[2] >= 3138:
        return
    r = next(rows(run(v, False)))
    return [-r[1], r[2], c, hp, p[:15], r[:15]]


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
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:2])
    Path("twinfollow-search.json").write_text(json.dumps(out) + "\n")
