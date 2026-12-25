from twinleap import (
    Path,
    ThreadPoolExecutor,
    chosen,
    encode,
    json,
    keyboard,
    os,
    product,
    rows,
    run,
)


def arc(c):
    cut, j, h, g, m = c
    return (
        chosen[: 2 * cut]
        + keyboard(encode(f"l{j - cut} lj{h} ls uj{g - 1} ls ljq lj50"))
        if not m
        else chosen[: 2 * cut]
        + keyboard(encode(f"l{j - cut} lj{h - m} j{m} ls uj{g - 1} ls ljq lj50"))
    )


def test(c):
    b = arc(c)
    p = next(rows(run(b[: 2 * 9058], False)))
    hp = [
        int(v.split(",")[3])
        for v in p[-1].split("|")
        if v.startswith(("322,368,", "322,336,"))
    ]
    return [max(hp), sum(hp), c, hp, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert arc((8976, 8992, 27, 4, 0))[: 2 * 9024] == chosen[: 2 * 9024]
    jobs = [
        c
        for c in product(
            range(8967, 8982), range(8982, 9001), range(23, 31), range(3, 6), [0, 6, 14]
        )
        if 14 <= c[1] - c[0] <= 18 and c[1] + c[2] <= 9019
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(p[0] <= 968 for p in out), out[:2])
    Path("twinarc-search.json").write_text(json.dumps(out) + "\n")
