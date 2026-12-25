from collections import Counter

from stoneland import Path, ThreadPoolExecutor, ast, base, random, route, rows, run


def aim(c):
    case, t, l, h = c
    b = bytearray(route(case))
    for i in range(t, t + l):
        b[2 * i] &= 127
    for i in range(h, h + 20):
        if b[2 * i] & 128:
            b[2 * i] |= 4
    return b


def test(c):
    b = aim(c)
    d = (len(base) - len(b)) // 2
    r = next(rows(run(b[: 2 * (2197 - d)], False)))
    return -r[7], -r[3] // 512, -d, r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(6910)
    options = ast.literal_eval(Path(".local/stonefront").read_text())[:130]
    cases = [
        (
            (
                g.choice(options)[-1],
                g.randint(47, 50),
                g.randint(7, 10),
                g.randint(20, 38),
                g.randint(7, 10),
            ),
            g.randint(1730, 1900),
            g.randint(1, 48),
            g.randint(1800, 1960),
        )
        for _ in range(3500)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    far = [x for x in out if x[1] < -1240 and x[2] < 0]
    print(len(far), Counter(z[0] for z in far), far[:2], out[:1])
    Path(".local/stoneaim").write_text(repr(out))
