from snakeslope import (
    Path,
    ThreadPoolExecutor,
    best,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)


def jump(c):
    t, j, k, stop = c
    v = bytearray(best[: 2 * t])
    for i in range(t, stop):
        v += encode(
            "l"
            + "j" * (i != j and i < k)
            + "s" * (i % 2 == 0 and i < k - 1)
            + "q" * (i == k)
        )
    return keyboard(v + encode("dj d45"))


def test(c):
    b = jump(c)
    p = next(rows(run(b, False)))
    if not 1573 * 512 < p[3] < 1601 * 512:
        return
    a = list(rows(run(b).split("@ 7400 ", 1)[1]))
    ground = next((r for r in a if r[4] > 130 * 512 and r[10] & 8), None)
    if ground:
        return [ground[0], ground[3], c, ground[:15]]


if __name__ == "__main__":
    jobs = [
        (t, j, k, s)
        for t, j, k in product(
            range(7389, 7399, 2), range(7400, 7406), range(7411, 7425, 2)
        )
        for s in range(7426, 7447, 2)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("slopeblastjump-search.json").write_text(json.dumps(out) + "\n")
