from orbitreserve import Counter, Path, ThreadPoolExecutor, ast, random, rows, run, save
from run import encode

source = save(ast.literal_eval(Path(".local/orbitreserve").read_text())[0][-1])[:21114]


def drop(c):
    i, j, k, m, d = c
    b = bytearray(source + encode(f"l lj{i} l{j} r{k} .250"))
    for t in range(10558, 10558 + m, 2):
        b[2 * t] |= 128 | d
    return b


def test(c):
    r = next(rows(run(drop(c)[:21614], False)))
    if r[7] and r[4] // 512 == 304:
        return -r[7], abs(346 - r[3] // 512), r[3] // 512, r[12], c


if __name__ == "__main__":
    g = random.Random(811)
    cases = [
        (
            g.randint(1, 47),
            g.randint(1, 90),
            g.randint(35, 125),
            g.randint(0, 192),
            g.choice([0, 4, 8]),
        )
        for _ in range(1600)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(out),
        Counter(z[0] for z in out),
        sum(z[0] <= -5 and 180 <= z[2] <= 390 for z in out),
        out[:2],
    )
    Path(".local/orbitland").write_text(repr(out))
