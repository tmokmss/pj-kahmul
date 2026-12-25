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


def glide(c):
    n, t, h = c
    return paths[n][: 2 * t] + keyboard(encode("ljf" + str(h) + " l ljf60"))


paths = [
    flight(r)
    for r in [
        (8047, 8312, 0),
        (8048, 8310, 0),
        (8053, 8306, 0),
        (8049, 8309, 1),
        (8054, 8306, 0),
    ]
]


def test(c):
    b = glide(c)
    p = next(rows(run(b, False)))
    if p[3] > 1090 * 512:
        return
    a = list(rows(run(b).split("@ 8570 ", 1)[1]))
    r = next(
        (r for r in a if r[3] < 1142 * 512 and 188 * 512 <= r[4] <= 199 * 512), None
    )
    if r:
        return [r[2], p[3], c, r[:15]]


if __name__ == "__main__":
    cases = list(product(range(len(paths)), range(8578, 8604), range(1, 11)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3])
    Path("mesapass-search.json").write_text(json.dumps(out) + "\n")
