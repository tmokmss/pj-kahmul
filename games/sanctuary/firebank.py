import ast

from eyeammo import Path, ThreadPoolExecutor, edit, rows, run
from select_run import compact

options = ast.literal_eval(Path(".local/eyeammo").read_text())


def burst(c):
    z, t, period, width = c
    b = edit(z[-1])
    for i in range(t, min(11454, t - z[0] * period), period):
        b[2 * i + 1] = 1
        b[2 * (i + width) + 1] = 2
    return b


def test(c):
    b = burst(c)
    r = next(rows(run(b, False)))
    if r[1] == 91:
        return r[2], -r[7], c


if __name__ == "__main__":
    cases = [
        (z, t, p, w)
        for z in options
        if z[0] <= -4 and z[3] == 259
        for t in (11290, 11294, 11300, 11308, 11326, 11350)
        for p, w in ((4, 2), (6, 2), (6, 4), (8, 2), (8, 4))
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(z[0] <= 7004 for z in out), out[:2])
    Path(".local/firebank").write_text(repr(out))
    if out and out[0][0] < 7051:
        b = burst(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("firebank.txt").write_text(compact(b[: 2 * n]))
