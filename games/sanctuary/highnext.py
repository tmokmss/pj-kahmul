import ast

from highpair import Path, ThreadPoolExecutor, build, encode, random, re, rows, run

starts = [
    z[-1] for z in ast.literal_eval(Path(".local/highpair").read_text()) if z[0] == -2
]


def move(c):
    choice, i, j, k, t = c
    b = build(choice)[: 2 * i] + encode(f"lj l lj{j} r{k} " + f"djf{t} df5 " * 20)
    return b[: 2 * 3891]


def test(c):
    r = next(rows(run(move(c), False)))
    if r[7]:
        m = re.search("322,1792,136,([0-9]+),([0-9]+)", r[-1])
        if m:
            return -int(m[2]), int(m[1]), -r[7], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(863)
    cases = [
        (
            g.choice(starts),
            g.randint(3760, 3780),
            g.randint(7, 32),
            g.randint(1, 20),
            g.randint(1, 4),
        )
        for _ in range(2600)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] == -2 for z in out), out[:2])
    Path(".local/highnext").write_text(repr(out))
