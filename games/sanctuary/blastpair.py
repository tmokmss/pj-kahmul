import re

from maxdrops import Path, ThreadPoolExecutor, a, rows, run


def salvo(c):
    i, j, k, *extra = c
    b = a[: 2 * 6140]
    for h in range(6074, 6140):
        b[2 * h] &= 127
        b[2 * h + 1] = 0
    b[2 * (i - 2) + 1] = 1
    b[2 * i] |= 128
    if j:
        b[2 * (i + j)] |= 128
    for h in range(6090, 6090 + k):
        b[2 * h] |= 64
    for x in extra:
        b[2 * x] |= 128
    return b


def test(c):
    b = salvo(c)
    r = next(rows(run(b, False)))
    hp = {int(x): int(v) for x, v in re.findall(r"322,(336|368),184,(\d+),", r[-1])}
    if len(hp) == 2 and r[11] == 10:
        return hp[336], hp[368], r[14], r[7], c


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(
                    test,
                    [
                        (i, j, k)
                        for i in range(6077, 6124)
                        for j in (0, 2, 4, 6, 10, 14)
                        for k in (0, 3, 7, 11, 14)
                    ],
                ),
            )
        )
    print(
        len(out), out[:3], sum(z[0] < 1000 for z in out), sum(z[1] <= 968 for z in out)
    )
    Path(".local/blastpair").write_text(repr(out))
