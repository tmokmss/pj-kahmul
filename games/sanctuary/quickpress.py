from quickgate import Path, ThreadPoolExecutor, ast, encode, gate, random, rows, run


def attack(c):
    g, off, j, n, d, m = c
    b = gate(g)
    t = len(b) // 2
    b += encode("uf" + str(off) + " " + "p us q us " * 60)
    for i in list(range(j, j + n)) + list(range(j + n + d, j + n + d + m)):
        b[2 * (t + i)] |= 64
    return b[: 2 * (t + 210)]


def test(c):
    b = attack(c)
    r = next(rows(run(b, False)))
    if r[15] == 0 and r[7]:
        z = next((z for z in rows(run(b)) if z[16] == 501), None)
        if z:
            return z[2], -z[7], z[0], z[11], c


if __name__ == "__main__":
    g = random.Random(132)
    gates = [
        z[-1]
        for z in ast.literal_eval(Path(".local/quickgate2").read_text())
        if z[0] <= -30 and z[1] <= 4220
    ]
    print(len(gates), flush=True)
    cases = [
        (
            g.choice(gates),
            g.randint(1, 9),
            g.randint(30, 74),
            g.randint(1, 14),
            g.randint(1, 9),
            g.randint(10, 35),
        )
        for _ in range(1800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:3])
    Path(".local/quickpress").write_text(repr(out))
