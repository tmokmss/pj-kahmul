import random
from collections import Counter

from select_run import compact
from shaftedge import Path, ThreadPoolExecutor, ast, launch, rows, run


def make(c):
    case, t, n = c
    d = 2906 - case[0][0][0][0]
    b = launch(case)
    for i in range(t - d, t + n - d):
        b[2 * i] &= 127
    return b[: 15908 - 2 * d] + b[15910 - 2 * d :]


def check(c):
    b = make(c)
    r = next(rows(run(b, False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else -r[2], r[1], c


if __name__ == "__main__":
    g = random.Random(142)
    options = ast.literal_eval(Path(".local/shaftedge").read_text())
    cases = [
        (z[-1], g.randint(6050, 6435), g.randint(1, 80))
        for z in options
        if z[0] < 0 and z[1] <= 890
        for _ in range(150)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(check, cases))
    Path(".local/shaftpress").write_text(repr(out))
    print(Counter(x[2] for x in out), out[:1])
    if out[0][0] < 0:
        b = make(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("shaftpress.txt").write_text(compact(b[: 2 * n]))
