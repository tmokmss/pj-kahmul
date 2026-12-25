from select_run import compact
from twinrise import Path, ThreadPoolExecutor, json, keyboard, product, route, rows, run


def skip(c):
    d, i, n = c
    b = bytearray(route)
    for j in range(i, i + n):
        b[2 * j] &= 127
        b[2 * j + 1] &= 127
    return b[: 2 * 8820] + b[2 * (8820 + d) :]


def test(c):
    b = skip(c)
    p = next(rows(run(b, False)))
    return [-p[1], p[2], c, p[:15]]


if __name__ == "__main__":
    jobs = [(d, 8820, 0) for d in range(1, 41)] + list(
        product(range(10, 16), range(8800, 8880, 4), [2, 4, 8, 14, 24, 36])
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs), key=lambda p: (p[0], p[1], p[2][2]))
    print(len(out), sum(p[0] == -91 for p in out), out[:2])
    Path("delaygate-search.json").write_text(json.dumps(out) + "\n")
    v = skip(out[0][2])
    assert v == keyboard(v) and out[0][0] == -91
    Path("delaygate.txt").write_text(compact(v))
