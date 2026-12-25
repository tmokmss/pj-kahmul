import random

from rockjoin import Path, ThreadPoolExecutor, ast, encode, join, rows, run

starts = ast.literal_eval(Path(".local/rockresume").read_text())[:113]


def fly(c):
    z, i, j, k, l, m = c
    return join(z)[: 2 * z[1]] + encode(
        f"rf{i} rjf{j} r rjf50 rf{k} rjf{l} r rjf50 rf{m} rj r rjf50 rf80"
    )


def test(c):
    r = next(rows(run(fly(c)[: 2 * (c[0][1] + 220)], False)))
    if r[7] >= 40:
        return -r[3], r[2], r[4] // 512, -r[7], c


if __name__ == "__main__":
    g = random.Random(642)
    cases = [
        (
            g.choice(starts),
            g.randint(1, 6),
            g.randint(2, 24),
            g.randint(1, 20),
            g.randint(1, 17),
            g.randint(1, 25),
        )
        for _ in range(2100)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(-z[0] >= 2100 * 512 and z[1] <= 1805 for z in out), out[:2])
    Path(".local/rockboost").write_text(repr(out))
