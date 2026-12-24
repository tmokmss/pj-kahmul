from random import Random

from shiftboss import Path, ThreadPoolExecutor, rows, run, shift


def build(c):
    i, t, h, n = c
    b = bytearray(shift(i))
    b[20535] = 0
    b[20603] = 0
    b[t * 2 + 1] = 1
    b[h * 2 + 1] = 2
    for k in range(10333, 10333 + n):
        b[k * 2] |= 2
    return b


def test(c):
    b = build(c)
    r = next(rows(run(b[:20744], False)))
    if r[16] == 222:
        z = next(rows(run(b[:21928], False)))
        return -z[16], -z[7], z[17] // 512, c
    return -r[16], r[15], r[17] // 512, c


if __name__ == "__main__":
    g = Random(613)
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            pool.map(
                test,
                [
                    (
                        g.randint(-62, 12),
                        g.randint(10247, 10278),
                        g.randint(10286, 10314),
                        g.randint(0, 9),
                    )
                    for _ in range(1536)
                ],
            )
        )
    Path(".local/shiftshot").write_text(repr(out))
    print(sum(z[0] <= -300 for z in out), out[:5])
