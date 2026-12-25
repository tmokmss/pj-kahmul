import random
from collections import Counter

from capturn import Path, ThreadPoolExecutor, a, encode, rows, run


def move(c):
    i, t, f, s, j, k, n = c
    b = bytearray(a[:1282] + encode("r110"))
    for x in range(641, 641 + i):
        b[2 * x] = 1
    if t:
        b[2 * t] = 72
        b[2 * t + 2] = 66
    b[2 * s :] = encode(f"l{j} lj{k} l lj{n} l96")
    b[2 * f] |= 128
    return b


def test(c):
    r = next(rows(run(move(c)[:1500], False)))
    if r[12] == 2 and r[13] >= 1 and r[7]:
        return r[3] // 512, -r[4] // 512, -r[13], c


if __name__ == "__main__":
    g = random.Random(9332)
    cases = [
        (
            g.randint(0, 7),
            g.randint(660, 678) if d else 0,
            g.randint(679, 688),
            g.randint(674, 690),
            g.randint(1, 9),
            g.randint(1, 4),
            g.randint(1, 12),
        )
        for d in (0, 1)
        for _ in range(2400)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        Counter(bool(z[-1][1]) for z in out),
        sum(z[0] <= 240 and z[1] <= -510 for z in out),
        out[:2],
    )
    Path(".local/capkick").write_text(repr(out))
