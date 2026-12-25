from detachpit import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    off,
    on,
    product,
    rows,
    run,
    w,
)
from select_run import compact


def step(c):
    d, s, n, k = c
    start = w[:432]
    if d:
        start += keyboard(encode("dj"))
    return (
        start
        + encode("l") * (s - 216 - d)
        + keyboard(encode("lj")) * (n - 1)
        + keyboard(encode("lji"))
        + off
        + encode("l")
        + keyboard(encode("li"))
        + on
        + encode("l") * k
        + encode("r") * (110 - k)
    )


def test(c):
    b = step(c)
    p = next(rows(run(b[: 2 * (215 + 216 + 164)], False)))
    if p[7] == 50 and p[4] >= 380 * 512:
        r = next(r for r in rows(run(b)) if r[4] >= 380 * 512)
        return [r[2], r[3], r[8], r[0], c]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(
                    test,
                    product(range(2), range(231, 266), range(1, 11), range(16, 85, 8)),
                ),
            )
        )
    print(len(out), out[:4])
    Path("detachstair.json").write_text(json.dumps(out) + "\n")
    if out:
        Path(".local/stair.txt").write_text(compact(step(out[0][-1])))
