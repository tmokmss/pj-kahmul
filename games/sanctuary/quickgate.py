import random

from earlyblast import Path, ThreadPoolExecutor, ast, rows, run, shoot
from run import encode

base = encode(Path("charged.txt").read_text())
starts = ast.literal_eval(Path(".local/earlyblast").read_text())[:10]


def gate(c):
    n, t, k, j, l, m = c
    _, i, _, s = starts[n]
    b = shoot(s)[: 2 * t]
    b[2 * (s[3] + 1) + 1] = 2
    b += encode(f"ujf{k} r rjf{j} lf{l}")
    end = 6359 + i - 6177 + m
    b += encode(f"uf{end - len(b) // 2}")
    return b + base[2 * 6359 : 2 * 6572]


def test(c):
    b = gate(c)
    r = next(rows(run(b, False)))
    if r[7] and r[3] < 180 * 512:
        return -r[7], r[2], r[3] // 512, r[4] // 512, r[9], r[12], c


if __name__ == "__main__":
    g = random.Random(258)
    cases = [
        (
            g.randrange(10),
            g.randint(6135, 6144),
            g.randint(6, 20),
            g.randint(7, 23),
            g.randint(5, 23),
            g.randint(-20, 18),
        )
        for _ in range(1800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:4])
    Path(".local/quickgate2").write_text(repr(out))
