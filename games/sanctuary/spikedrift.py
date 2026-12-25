from detach import off, on
from elbowshelfcheck import (
    Path,
    ThreadPoolExecutor,
    chosen,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)


def descent(c):
    h, i = c
    b = bytearray(chosen[: 2 * (i + 1)])
    for t in range(8944, 8951):
        for j in range(2 * t, 2 * t + 2):
            b[j] = b[j] & 191 | 64 * (t != 8939 + h)
    for t in range(8976, i + 1):
        b[2 * t] |= 64
        b[2 * t + 1] |= 64
    b[2 * i] |= 32
    return keyboard(b) + off + keyboard(encode("l li")) + on + encode("l50")


def test(c):
    b = descent(c)
    a = rows(run(b).split("@ 8973 ", 1)[1])
    r = next((r for r in a if r[10] & 8 and r[4] == 224 * 512), None)
    if r:
        return [r[2], c, r[:15]]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(None, pool.map(test, product(range(5, 12), range(8964, 8991))))
        )
    print(len(out), out[:2])
    Path("spikedrift-search.json").write_text(json.dumps(out) + "\n")
