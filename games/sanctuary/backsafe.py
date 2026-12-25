import random

from backpress import Counter, Path, ThreadPoolExecutor, retreat, rows, run

base = retreat((0, 0, -1))


def safe(c):
    t, p, q, d = c
    b = bytearray(base)
    for j in range(6208, 6258):
        b[2 * j] = (b[2 * j] & ~64) | 64 * int(j < t)
    for j in range(p, q):
        b[2 * j] = (b[2 * j] & ~140) | d | 128 * (j % 2 == 0)
    return b


def test(c):
    r = next(rows(run(safe(c)[:12732], False)))
    return -r[7], r[12], r[3] // 512, r[16], c


if __name__ == "__main__":
    g = random.Random(514)
    cases = [
        (g.randint(6217, 6256), p, p + g.randint(1, 57), g.choice([0, 4, 8]))
        for p in g.choices(range(6164, 6246), k=1600)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    good = [z for z in out if z[0] <= -33 and z[1] == 1 and z[2] < 180]
    print(len(out), Counter(z[0] for z in out), len(good), good[:2])
    Path(".local/backsafe").write_text(repr(out))
