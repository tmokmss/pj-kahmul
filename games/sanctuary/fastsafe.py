import random

from fastjoin import Path, ThreadPoolExecutor, ast, compact, join, rows, run


def change(c):
    z, i, j, t, n = c
    b = join(z)
    for s, m in [(i, j), (t, n)]:
        for h in range(s, s + m):
            b[2 * h] &= 127
    return b


def test(c):
    b = change(c)
    r = next(rows(run(b, False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else -r[2], r[1], r[7], c


if __name__ == "__main__":
    g = random.Random(632)
    choices = [
        z
        for z in ast.literal_eval(Path(".local/fastwall").read_text())
        if z[1] <= 455 and z[3] <= -40
    ]
    print(len(choices), flush=True)
    cases = [
        (
            g.choice(choices),
            g.randint(5317, 5490),
            g.randint(1, 98),
            g.randint(5510, 5620),
            g.randint(1, 45),
        )
        for _ in range(1800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    from collections import Counter

    print(Counter(z[2] for z in out), out[:2])
    Path(".local/fastsafe").write_text(repr(out))
    if out[0][0] < 0:
        b = change(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("fastsafe.txt").write_text(compact(b[: 2 * t]))
