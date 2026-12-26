from twinclimb import (
    Path,
    ThreadPoolExecutor,
    dive,
    encode,
    json,
    keyboard,
    os,
    product,
    rows,
    run,
)


def surge(c):
    k, t, h, first, g = c
    b = bytearray(
        dive((9152, 2, k))[: 2 * t] + keyboard(encode("ls uj" + str(h) + " l lj80"))
    )
    for i in (first, t + g):
        b[i * 2] |= 128
        b[i * 2 + 1] |= 128
    return b


def check(c):
    p = next(rows(run(surge(c)[: 2 * 9250], False)))
    h = [
        int(v.split(",")[3])
        for v in p[-1].split("|")
        if v.startswith(("322,368,", "322,336,"))
    ]
    if len(h) == 2:
        return [max(h), sum(h), c, h, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(range(11, 18), range(9187, 9212), [1, 2, 3], [9156, 9175, 9181], [4, 6])
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(check, jobs)))
    print(len(jobs), len(out), sum(r[0] <= 968 for r in out), out[:2])
    Path("twinsurge-search.json").write_text(json.dumps(out) + "\n")
