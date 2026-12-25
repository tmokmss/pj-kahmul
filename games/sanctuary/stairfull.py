from select_run import compact
from stairdoor import Path, a, ast, go, rows, run


def route(c):
    n, case = c
    return go(case)[: 2 * (7858 + n - 1)] + a[15936:]


best = ast.literal_eval(Path(".local/stairdoor").read_text())[0]
if __name__ == "__main__":
    b = route(best)
    z = next(rows(run(b, False)))
    assert z[1] == 91
    print(z[:8])
    Path("stairfull.txt").write_text(compact(b))
