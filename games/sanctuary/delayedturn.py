from detach import (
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
)

base = encode(Path("curvejoin.txt").read_text())


def turn(c):
    k, t, hold, boost = c
    b = bytearray(base[: 2 * 253] + off)
    for i in range(253, 381):
        b += keyboard(
            bytes(
                [
                    (1 if i < k else 2)
                    | 64 * (t - hold <= i < t or i >= boost)
                    | 32 * (i == t - 1),
                    0,
                ]
            )
        )
        if i == t - 1:
            b += on
    return bytes(b)


def test(c):
    r = next(rows(run(turn(c), False)))
    if r[7] and r[3] >= 154 * 512 and r[4] >= 378 * 512:
        return [-r[3], c, r[:15]]


if __name__ == "__main__":
    jobs = [
        (k, t, h, b)
        for k, t, h, b in product(
            range(306, 338, 2), range(346, 359, 2), [0, 1, 3, 5, 8], range(353, 360)
        )
        if t < b
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("delayedturn-search.json").write_text(json.dumps(out) + "\n")
