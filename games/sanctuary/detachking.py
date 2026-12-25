from detach import encode, off, on
from detachshotcheck import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    rows,
    run,
    winner,
)
from select_run import compact


def king(c):
    direction, h, n, j, g = c
    return (
        winner[:22572]
        + keyboard(encode(direction + "js"))
        + keyboard(encode("rjs")) * (h - 1)
        + keyboard(encode("rs"))
        + keyboard(encode("rjs")) * (n - 1)
        + keyboard(encode("rjis"))
        + off
        + keyboard(encode("rs ris"))
        + on
        + keyboard(encode("rs")) * g
        + keyboard(encode("rjs")) * j
        + keyboard(encode("rs rjs55"))
    )


def test(c):
    b = king(c)
    r = next(rows(run(b, False)))
    if r[2] >= 4209 or r[7] != 21:
        return
    i = 11286 + 216 + r[2] - 4098
    v = b[: 2 * i] + winner[22794:]
    p = next(rows(run(v, False)))
    return [-p[1], p[2], r[2], r[3], i, c]


if __name__ == "__main__":
    jobs = list(
        product(["l", "r", ""], range(1, 5), [43, 47, 50], range(1, 6), range(5, 13))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), sum(x[0] == -91 for x in out), out[:2])
    Path("detachking-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        _, _, _, _, i, c = out[0]
        Path("detachking.txt").write_text(compact(king(c)[: 2 * i] + winner[22794:]))
