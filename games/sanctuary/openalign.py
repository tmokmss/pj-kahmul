import random

from openjoin import Counter, Path, ThreadPoolExecutor, ast, attack, base, rows, run

options = [
    x[-1] for x in ast.literal_eval(Path(".local/openjoin").read_text()) if x[5] == 370
]


def move(c):
    (case, n), p, q, t, l = c
    d = 10340 - n
    b = attack(case)[: 2 * (10090 - d)] + base[20180:]
    for i in range(10376, 10483):
        b[2 * (i - d) + 1] = 0
        b[2 * (i - d)] = (b[2 * (i - d)] & 127) | (
            128 if not t <= i < t + l and i % 2 == 1 else 0
        )
    b[2 * (p - d) + 1] = 1
    b[2 * (q - d) + 1] = 2
    return b


def check(c):
    d = 10340 - c[0][1]
    b = move(c)
    r = next(rows(run(b[: 2 * (10651 - d)], False)))
    if r[16] == 400:
        return -r[7], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(655)
    cases = [
        (
            g.choice(options),
            g.randint(10376, 10410),
            g.randint(10412, 10482),
            g.randint(10378, 10470),
            g.randint(0, 24),
        )
        for _ in range(1950)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(check, cases)))
    print(len(out), Counter(x[0] for x in out), out[:2])
    Path(".local/openalign").write_text(repr(out))
