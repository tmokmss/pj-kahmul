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


def volley(c):
    t, h, f, g = c
    b = bytearray(dive((t, 5, 15))[: 2 * (t + 24)] + keyboard(encode(f"uj{h} l lj80")))
    for i in [t + f, t + f + g, t + f + g + 4, t + f + g + 8]:
        b[2 * i] |= 128
        b[2 * i + 1] |= 128
    return b


def test(c):
    b = volley(c)
    p = next(rows(run(b[: 2 * 9250], False)))
    a = [
        int(v.split(",")[3])
        for v in p[-1].split("|")
        if v.startswith(("322,368,", "322,336,"))
    ]
    if len(a) == 2:
        return [max(a), sum(a), c, a, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(
            range(9155, 9164), range(2, 10), [20, 22, 34, 36, 38], [4, 8, 12, 16, 20]
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] <= 968 for r in out), out[:2])
    Path("twinloft-search.json").write_text(json.dumps(out) + "\n")
