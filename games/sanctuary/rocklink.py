from rockend import Path, ThreadPoolExecutor, ast, base, merge, rows, run


def test(c):
    b = merge(c)
    t = next(r[0] for r in rows(run(b)) if r[1] == 82)
    z = next(rows(run(b[: 2 * t] + base[6870:], False)))
    return z[1], z[2], z[7], c


if __name__ == "__main__":
    cases = [
        z[-1]
        for z in ast.literal_eval(Path(".local/rockend").read_text())
        if z[0] < 1965 and z[1] <= -40
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    from collections import Counter

    print(Counter(z[0] for z in out), out[-1])
    Path(".local/rocklink").write_text(repr(out))
    from select_run import compact

    best = min(z for z in out if z[0] == 91)
    b = merge(best[-1])
    t = next(r[0] for r in rows(run(b)) if r[1] == 82)
    b = b[: 2 * t] + base[6870:]
    t = next(r[0] for r in rows(run(b)) if r[1] == 91)
    Path("rocklink.txt").write_text(compact(b[: 2 * t]))
