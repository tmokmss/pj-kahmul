from detach import off, on
from ledgehop import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    rows,
    run,
    winner,
)
from run import encode


def arc(c):
    j, t, u, h = c
    b = winner[: 2 * j] + keyboard(encode("l lj l " + f"lj{t - j - 3} l uj{u} l"))
    b += winner[8214 * 2 : 8431 * 2]
    return (
        b
        + keyboard(encode(f"lj{h} lji"))
        + off
        + keyboard(encode("l li"))
        + on
        + keyboard(encode("lf50"))
    )


def test(c):
    b = arc(c)
    p = next(rows(run(b, False)))
    if p[3] >= 1306 * 512 or p[7] < 35:
        return
    a = rows(run(b).split("@ 8620 ", 1)[1])
    q = next(
        (
            p
            for p in a
            if p[3] < 1306 * 512
            and p[4] <= 176 * 512
            and p[5] < -1150
            and p[2] < 2546
            and p[21] == 292
        ),
        None,
    )
    if q:
        return [q[2], c, q[:15]]


if __name__ == "__main__":
    jobs = list(
        product(range(8162, 8167), range(8184, 8194), range(10, 22), [1, 4, 7, 10, 13])
    )
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("ledgearc-search.json").write_text(json.dumps(out) + "\n")
