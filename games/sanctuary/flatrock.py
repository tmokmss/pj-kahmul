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

base = encode(Path("mesatwin.txt").read_text())


def rise(c):
    start, j, up, h = c
    v = (
        base[: 2 * start]
        + keyboard(encode("rji"))
        + off
        + keyboard(encode("r ri"))
        + on
        + encode("r6")
    )
    v += encode("rjo") * j + encode("r")
    if up:
        v += encode("rujo") * up + encode("r")
    return (
        v
        + encode("rjo") * (h - 1)
        + keyboard(encode("rji"))
        + off
        + keyboard(encode("r ri"))
        + on
    )


def test(c):
    v = rise(c)
    a = list(rows(run(v + encode("r20")).split("@ 4200 ", 1)[1]))
    land = next(
        (
            r
            for r in a
            if r[0] >= len(v) // 2
            and r[3] >= 1470 * 512
            and r[4] <= 179 * 512
            and r[10] & 8
            and r[7] == 40
        ),
        None,
    )
    if land:
        return [land[2], -land[3], c, land[:11]]


if __name__ == "__main__":
    jobs = [
        (t, j, u, 50 - u - d)
        for t, j, u, d in product(range(3979, 3991), range(15, 40), range(6), [0, 4, 8])
        if j + u * 2 <= 42
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1], sum(not r[2][2] for r in out))
    Path("flatrock-search.json").write_text(json.dumps(out) + "\n")
