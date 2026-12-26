from centerhold import (
    Path,
    ThreadPoolExecutor,
    compact,
    hold,
    json,
    keyboard,
    product,
    rows,
    run,
)


def change(c):
    start, end, swap = c
    b = bytearray(hold((775, 783, 5, 800, 5)))
    b[2 * 7485 + 1] |= 1
    b[2 * 7486 + 1] |= 2
    if swap:
        b[2 * 7568 + 1] |= swap
        b[2 * 7569 + 1] |= 3 - swap
    for i in range(start, end):
        b[2 * i] &= 127
        b[2 * i + 1] &= 127
    return b


def test(c):
    b = change(c)
    r = next(rows(run(b, False)))
    return [-r[1], r[2], c, r[:15]]


if __name__ == "__main__":
    jobs = [
        c
        for c in product(range(7480, 7569, 6), range(7487, 7579, 5), range(3))
        if c[0] < c[1]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("centerxp-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        b = change(out[0][2])
        assert keyboard(b) == b
        Path("centerxp.txt").write_text(compact(b))
