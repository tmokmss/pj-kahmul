import random

from fastjoin import Path, ThreadPoolExecutor, ast, compact, join, rows, run


def swap(c):
    z, i, j = c
    b = join(z)
    b[2 * i + 1] = 2
    b[2 * j + 1] = 1
    return b


def test(c):
    b = swap(c)
    r = next(rows(run(b, False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else -r[2], r[1], r[7], c


if __name__ == "__main__":
    g = random.Random(713)
    choices = [
        z
        for z in ast.literal_eval(Path(".local/fastwall").read_text())
        if z[1] <= 455 and z[3] <= -40
    ]
    cases = [
        (g.choice(choices), g.randint(5495, 5560), g.randint(5563, 5645))
        for _ in range(1600)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    from collections import Counter

    print(Counter(z[2] for z in out), out[:1])
    Path(".local/fastswap").write_text(repr(out))
    if out[0][0] < 0:
        b = swap(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("fastswap.txt").write_text(compact(b[: 2 * t]))
