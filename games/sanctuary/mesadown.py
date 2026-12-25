from mesaflight import (
    Path,
    ThreadPoolExecutor,
    encode,
    flight,
    json,
    keyboard,
    product,
    rows,
    run,
)


def down(c):
    start, n, j, hold = c
    b = flight((8057, 8327, 0))[: 2 * start]
    return (
        b
        + keyboard(encode("ldis . e")) * n
        + keyboard(encode("ldf" + str(j) + " ljf" + str(hold) + " l ljf45"))
    )


def test(c):
    b = down(c)
    p = next(rows(run(b, False)))
    if p[3] > 1100 * 512:
        return
    a = list(rows(run(b).split("@ 8570 ", 1)[1]))
    r = next(
        (r for r in a if r[3] < 1142 * 512 and 188 * 512 <= r[4] <= 199 * 512), None
    )
    if r:
        return [r[2], p[3], c, r[:15]]


if __name__ == "__main__":
    cases = list(
        product(
            range(8573, 8584), [0, 3, 6, 9, 12, 15], [2, 5, 8, 11, 14, 17], [1, 3, 5]
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3])
    Path("mesadown-search.json").write_text(json.dumps(out) + "\n")
