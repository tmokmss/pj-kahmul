import ast

from orbitedge import Path, ThreadPoolExecutor, place, rows, run
from select_run import compact


def test(c):
    r = next(rows(run(place(c), False)))
    if r[1] == 91:
        return r[2], -r[7], c


if __name__ == "__main__":
    options = ast.literal_eval(Path(".local/orbitedge").read_text())
    cases = sorted(
        {
            (t, p, q, i, 38, l)
            for t in range(11175, 11181)
            for p in (11198, 11200, 11202)
            for q in range(11248, 11256)
            for i in range(11221, 11233)
            for l in (2,)
        }
        | {x[-1] for x in options if x[0] <= 100}
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(z[0] < 6893 for z in out), out[:2])
    Path(".local/orbitbest").write_text(repr(out))
    b = place(out[0][-1])
    t = next(r[0] for r in rows(run(b)) if r[1] == 91)
    Path("orbitbest.txt").write_text(compact(b[: 2 * t]))
