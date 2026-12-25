from dualfuse import a
from fusecross import Counter, Path, ThreadPoolExecutor, ast, cross, rows, run


def joined(z):
    return cross(z[-1])[: 2 * (z[0] + 1944)] + a[11186:]


def test(z):
    b = joined(z)
    r = next(rows(run(b, False)))
    return r[1], r[2], r[7], r[16], z


if __name__ == "__main__":
    cases = [
        z for z in ast.literal_eval(Path(".local/fusecross").read_text()) if z[0] < 3649
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[0] for z in out), Counter(z[3] for z in out), out[-1:])
    Path(".local/fusejoin").write_text(repr(out))
    wins = [z for z in out if z[0] == 91]
    if wins:
        from select_run import compact

        b = joined(wins[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("fusejoin.txt").write_text(compact(b[: 2 * n]))
