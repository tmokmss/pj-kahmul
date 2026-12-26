import os

from twindive import (
    Path,
    ThreadPoolExecutor,
    dive,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)


def climb(c):
    t, n, k, first, h, g = c
    ascent = t + 5 + n + k
    b = bytearray(
        dive((t, n, k))[: ascent * 2] + keyboard(encode("ls uj" + str(h) + " l lj80"))
    )
    for i in (first, ascent + g):
        b[i * 2] |= 128
        b[i * 2 + 1] |= 128
    return b


def test(c):
    b = climb(c)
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
    jobs = [
        (t, n, k, a, h, g)
        for (t, n), k, a, h, g in product(
            [(9152, 2), (9153, 2), (9155, 5), (9156, 5), (9158, 5), (9160, 5)],
            range(11, 26),
            [9150, 9156, 9162, 9168],
            range(1, 6),
            [4, 6, 8],
        )
        if h < g and a < t + 5 + n + k - 5
    ]
    with ThreadPoolExecutor(7) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] <= 968 for r in out), out[:2])
    Path("twinclimb-search.json").write_text(json.dumps(out) + "\n")
