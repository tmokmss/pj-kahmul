from collections import Counter
from itertools import product

from thirdreturn import Path, ThreadPoolExecutor, compact, join, rows, run


def build(c):
    i, n, t, h = c
    b = bytearray(join((i, n)))
    b[2 * (4316 - n - t) + 1] = 2
    b[2 * (4316 - n + h) + 1] = 1
    return b


def test(c):
    b = build(c)
    r = next(rows(run(b[: 2 * (5050 - c[1])], False)))
    if r[3] // 512 <= 900 and r[7]:
        r = next(rows(run(b, False)))
    return -r[1], r[2], -r[7], c, r[3] // 512


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            pool.map(
                test, product(range(4), range(21, 61), [2, 5, 10, 16], [1, 4, 10, 15])
            )
        )
    print(Counter(-z[0] for z in out), out[:3], sum(z[-1] <= 900 for z in out))
    Path(".local/dropxp").write_text(repr(out))
    if out[0][0] == -91:
        Path(".local/xpwin").write_text(compact(build(out[0][3])))
