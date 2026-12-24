from collections import Counter
from itertools import product

from shiftboss import Path, ThreadPoolExecutor, base, rows, run


def build(c):
    start, w, d, phase = c
    b = bytearray(base)
    for i in range(start, 11607):
        k = i * 2
        b[k] &= 115
        b[k] |= d
        b[k + 1] = 0
        if i % 2 == phase:
            b[k] |= 128
    if start < 11541:
        b[2 * start + 1] = w
    else:
        b[2 * start + 1] = 0 if w == 2 else 2
    return b


def test(c):
    b = build(c)
    r = next(rows(run(b[:23212], False)))
    if r[16] == 420 and r[7]:
        z = next(rows(run(b[:23214], False)))
        return r[15], z[15], r[7], c


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(
                    test, product(range(10963, 11607, 13), (1, 2), (0, 4, 8), (0, 1))
                ),
            )
        )
    print(len(out), Counter(z[0] for z in out), Counter(z[1] for z in out), out[:2])
    Path(".local/opening").write_text(repr(out))
