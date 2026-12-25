import random

from capturn import Path, ThreadPoolExecutor, a, encode, rows, run


def dive(c):
    t, j, n, k, f, l, m = c
    b = bytearray(a[: 2 * t] + encode(f"r{j} rdj{n} r{k} l110"))
    for i in range(641, 641 + l):
        b[2 * i] = 1
    for i in range(641 + l, 651):
        b[2 * i] = 2
    b[2 * f] |= 128
    if m:
        for i in range(t + j + n + k, t + j + n + k + m):
            b[2 * i] |= 64
    return b


def test(c):
    r = next(rows(run(dive(c)[:1500], False)))
    if r[12] == 2 and r[13] >= 1 and r[7]:
        return r[3] // 512, -r[4] // 512, -r[13], c


if __name__ == "__main__":
    g = random.Random(730)
    cases = [
        (
            651,
            g.randint(6, 23),
            g.randint(1, 12),
            g.randint(1, 19),
            g.randint(668, 691),
            g.randint(0, 8),
            g.randint(0, 6),
        )
        for _ in range(4200)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] <= 240 and z[1] <= -510 for z in out), out[:2])
    Path(".local/capjet").write_text(repr(out))
