from orbitlaunch import Counter, Path, ThreadPoolExecutor, ast, compact, make, rows, run

options = ast.literal_eval(Path(".local/orbitlaunch").read_text())


def rush(c):
    idx, t, p, q = c
    b = make(options[idx][-1])
    for n in range(11160, 11257):
        b[2 * n + 1] = 0
        if n >= t:
            b[2 * n] = (b[2 * n] & ~13) | 2
    b[2 * p + 1] = 1
    b[2 * q + 1] = 2
    return b


def test(c):
    r = next(rows(run(rush(c), False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else r[15], -r[7], r[16], c


if __name__ == "__main__":
    cases = [
        (i, t, p, q)
        for i in range(4)
        for t in range(11163, 11184)
        for p in range(11184, 11202, 2)
        for q in (11244, 11254)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[3] for z in out), out[:2])
    Path(".local/orbitrush").write_text(repr(out))
    if out[0][0] < 0 and out[0][1] < 6893:
        b = rush(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("orbitrush.txt").write_text(compact(b[: 2 * t]))
