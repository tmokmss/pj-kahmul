from pressfinecheck import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    rows,
    run,
    selected,
)
from run import encode
from select_run import compact


def drop(c):
    hold, drift, start, angle = c
    return (
        selected[: 2 * 7436]
        + encode("q")
        + keyboard(encode("l")) * hold
        + encode("r") * drift
        + encode("d") * (start - hold - drift)
        + keyboard(encode("dj" + angle)) * (100 - start)
    )


def test(c):
    b = drop(c)
    p = next(rows(run(b, False)))
    return [p[4], p[3], c, p[:11]]


if __name__ == "__main__":
    cases = [
        c
        for c in product(
            range(0, 15, 2), range(0, 22, 2), range(10, 52, 4), ["", "l", "r"]
        )
        if sum(c[:2]) <= c[2]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases), reverse=True)
    print(len(out), out[0], sum(y >= 192 * 512 and p[7] > 0 for y, x, c, p in out))
    Path("slopedrop-search.json").write_text(json.dumps(out) + "\n")
    Path("slopedrop.txt").write_text(compact(drop(out[0][2])))
