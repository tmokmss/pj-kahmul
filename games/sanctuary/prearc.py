import random
import re

from prechat import Path, ThreadPoolExecutor, a, rows, run


def shoot(c):
    i, j, k, t = c
    b = bytearray(a[: 2 * 5695])
    for h in range(i - 1, k + 2):
        b[h * 2] &= 127
    b[2 * (i - 1) + 1] = 1
    b[2 * (k + 1) + 1] = 2
    for n in (i, j, k):
        b[2 * n] |= 128
    for n in range(t, 5627):
        b[2 * n] |= 64
    return b


def test(c):
    r = next(rows(run(shoot(c), False)))
    if r[7]:
        hp = [int(re.search(f"322,{x},184,([0-9]+)", r[-1])[1]) for x in [336, 368]]
        return *hp, -int("901" in r[-1][:22]), -r[7], r[3] // 512, c


if __name__ == "__main__":
    g = random.Random(9871)
    cases = [
        (
            g.randint(5548, 5570),
            g.randint(5612, 5629),
            g.randint(5631, 5656),
            g.randint(5588, 5605),
        )
        for _ in range(1500)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(out),
        sum(z[0] < 1000 for z in out),
        sum(z[1] <= 968 for z in out),
        sum(z[2] < 0 for z in out),
        out[:2],
    )
    Path(".local/prearc").write_text(repr(out))
