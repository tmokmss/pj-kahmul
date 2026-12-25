from twinrise import keyboard
from twinstrike import (
    Path,
    ThreadPoolExecutor,
    json,
    options,
    os,
    product,
    rows,
    run,
    strike,
)


def volley(c):
    k, first, gap, skip, third = c
    b = strike((k, first, gap))
    for i in range(9021, 9057):
        if (i - 9021) % (skip + 1) < skip:
            b[2 * i] &= 191
            b[2 * i + 1] &= 191
    for i in (third, third + 4):
        b[2 * i] |= 128
        b[2 * i + 1] |= 128
    return b


def test(c):
    b = volley(c)
    assert b == keyboard(b)
    p = next(rows(run(b[: 2 * 9093], False)))
    a = [
        int(v.split(",")[3])
        for v in p[-1].split("|")
        if v.startswith(("322,368,", "322,336,"))
    ]
    return [max(a), sum(a), c, a, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        c
        for c in product(
            range(len(options)),
            [6, 10, 14],
            [4, 12, 20],
            [1, 2, 3, 4],
            range(9048, 9062, 3),
        )
        if options[c[0]][0] + c[1] + c[2] < c[4] - 3
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(p[0] <= 968 for p in out), out[:2])
    Path("twinpulse-search.json").write_text(json.dumps(out) + "\n")
