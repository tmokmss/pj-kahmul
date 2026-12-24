from itertools import product

from select_run import compact
from shiftboss import Path, ThreadPoolExecutor, base, encode, rows, run

a = encode(Path(".local/shifteyes16").read_text())


def build(c):
    n, k, t = c
    b = bytearray(a + encode(f"rf{n} luf{k} uf400"))
    b[2 * (10921 + t) + 1] = 1
    return b[: 2 * 11336] + base[2 * 11366 :] + bytes(180)


def test(c):
    b = build(c)
    r = next(rows(run(b[:22672], False)))
    if not r[7] or abs(r[3] // 512 - 323) > 5:
        return
    z = next(rows(run(b, False)))
    return -z[1], z[2], -z[7], c, r[3] // 512, z[15]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(
                    test,
                    [
                        (n, n + q, t)
                        for n, q, t in product(range(26, 94), range(66, 86), [0, 34])
                    ],
                ),
            )
        )
    print(len(out), sum(z[0] == -91 for z in out), out[:4])
    Path(".local/shiftfloor").write_text(repr(out))
    if out and out[0][0] == -91:
        b = build(out[0][3])
        stop = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path(".local/floorwin").write_text(compact(b[: 2 * stop]))
