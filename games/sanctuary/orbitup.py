import ast

from orbitfire import Counter, Path, ThreadPoolExecutor, make, random, rows, run


def fire(c):
    case, t, k, j = c
    b = make(case)
    for n in range(t, t + k):
        b[2 * n] = (b[2 * n] & ~140) | 4 | (128 if (n + j) % 2 else 0)
    return b


def check(c):
    r = next(rows(run(fire(c)[:21114], False)))
    if r[7]:
        left = [
            int(x.split(",")[3]) - 899
            for x in r[-1].split("|")
            if x.startswith("342,") and x.strip().endswith(",21")
        ]
        return -int(r[16] in (400, 401)), len(left), sum(left), -r[7], r[16], c


if __name__ == "__main__":
    options = ast.literal_eval(Path(".local/orbitfire").read_text())[:23]
    g = random.Random(682)
    cases = [
        (
            g.choice(options)[-1],
            g.randint(10381, 10416),
            g.randint(2, 24),
            g.randrange(2),
        )
        for _ in range(1650)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(check, cases)))
    print(len(out), Counter(z[1] for z in out), out[:2])
    Path(".local/orbitup").write_text(repr(out))
