import random

from blastpair import Path, ThreadPoolExecutor, re, rows, run, salvo


def shoot(c):
    j, h, s, t, k = c
    b = salvo((6093, 6, 3)) + bytes(60)
    for x in range(6095, 6170):
        b[2 * x] = (
            int(x < k) | (64 if j <= x < j + h else 0) | (128 if x in (s, t) else 0)
        )
    return b


def test(c):
    r = next(rows(run(shoot(c), False)))
    m = re.search(r"322,336,184,(\d+),(\d+)", r[-1])
    if m and r[11] == 10:
        return -int(m[2]), int(m[1]), -r[14], r[3] // 512, c


if __name__ == "__main__":
    g = random.Random(88)
    cases = [
        (
            g.randint(6095, 6101),
            g.randint(1, 6),
            g.randint(6096, 6106),
            g.randint(6110, 6151),
            g.randint(6092, 6145),
        )
        for _ in range(1900)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:3], sum(z[0] == -2 for z in out))
    Path(".local/doubleblast").write_text(repr(out))
