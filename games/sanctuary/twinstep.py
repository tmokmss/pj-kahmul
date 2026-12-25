import os

from twinrise import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    product,
    route,
    rows,
    run,
)


def step(c):
    h, r, u, g = c
    s = r + u
    b = bytearray(
        route[: 2 * 8976]
        + keyboard(encode(f"lj{h} l lj{r - 8977 - h} l uj{u - 1} ls uj{g - 1} ls lj80"))
    )
    b[2 * (s - 6) + 1] |= 1
    return b


def test(c):
    b = step(c)
    p = next(rows(run(b[: 2 * 9095], False)))
    hp = [
        int(v.split(",")[3])
        for v in p[-1].split("|")
        if v.startswith(("322,368,", "322,336,"))
    ]
    return [max(hp), sum(hp), c, hp, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product([4, 6, 9, 12, 15], range(9001, 9032), range(4, 15), [4, 5]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(r[0] <= 968 for r in out), out[:2])
    Path("twinstep-search.json").write_text(json.dumps(out) + "\n")
