from detach import encode, keyboard, off, on
from farpair import Path, ThreadPoolExecutor, json, product, rows, run, selected


def rush(c):
    cut, j, h = c
    v = (
        selected[: cut * 2]
        + keyboard(encode("ljis"))
        + off
        + keyboard(encode("l lis"))
        + on
    )
    return (
        v
        + keyboard(encode("ls l")) * ((j - cut - 3) // 2)
        + keyboard(encode("ljf" + str(h) + " l ljf60"))
    )


def test(c):
    b = rush(c)
    p = next(rows(run(b, False)))
    if p[3] > 1152 * 512:
        return
    a = list(rows(run(b).split("@ 8315 ", 1)[1]))
    q = next(
        (r for r in a if r[3] < 1142 * 512 and 188 * 512 <= r[4] <= 199 * 512), None
    )
    if q:
        return [q[2], c, q[:15]]


if __name__ == "__main__":
    cases = list(product(range(8316, 8328, 2), range(8335, 8377, 2), [1, 3, 5, 8, 11]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3])
    Path("rockrush-search.json").write_text(json.dumps(out) + "\n")
