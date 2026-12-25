import random

from eyestop import Counter, Path, ThreadPoolExecutor, re, rows, run, stop


def bat(c):
    n, t, k, d = c
    b = stop((141, 9550, n, 2))
    for i in range(t, t + k):
        b[2 * i] = (b[2 * i] & ~140) | d | (128 if d and i % 2 == 0 else 0)
    return b


def test(c):
    b = bat(c)
    r = next(rows(run(b[:20962], False)))
    hp = [int(x) - 899 for x in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21", r[-1])]
    return -int(r[16] in (400, 401)), sum(hp), len(hp), -r[7], r[16], c


if __name__ == "__main__":
    g = random.Random(63)
    cases = [
        (g.choice([4, 5]), t, g.randint(2, 10220 - t), g.choice([0, 4, 8]))
        for t in g.choices(range(9948, 10217), k=1500)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(Counter(z[4] for z in out), out[:2])
    Path(".local/eyebat").write_text(repr(out))
