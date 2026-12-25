from rockrush import (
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
    selected,
)


def flight(c):
    release, cut, phase = c
    b = bytearray(selected[: 2 * cut])
    for t in range(8041, 8060):
        for i in (2 * t, 2 * t + 1):
            b[i] = b[i] & 191 | (64 if t < release else 0)
    return (
        b
        + keyboard(encode("ljis"))
        + off
        + keyboard(encode("l lis"))
        + on
        + keyboard(encode("ls l" if not phase else "l ls")) * 70
    )


def test(c):
    b = flight(c)
    r = next(rows(run(b[: 2 * 8581], False)))
    if r[3] < 1210 * 512:
        return [r[3], c, r[:15], r[-1][:150]]


if __name__ == "__main__":
    cases = list(product(range(8042, 8061), range(8290, 8328), [0, 1]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3])
    Path("mesaflight-search.json").write_text(json.dumps(out) + "\n")
