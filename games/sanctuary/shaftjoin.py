import ast
from collections import Counter

from select_run import compact
from shaftdrop import Path, ThreadPoolExecutor, a, dive, rows, run


def merge(z):
    return dive(z[-1])[: 2 * (z[0] + 1504)] + a[8820:]


def test(z):
    b = merge(z)
    r = next(rows(run(b, False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else -r[2], r[1], z


if __name__ == "__main__":
    cases = sorted(
        {
            z[-1]: z
            for z in ast.literal_eval(Path(".local/shaftdrop").read_text())
            if z[0] < 2906
        }.values()
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[2] for z in out), out[:2])
    Path(".local/shaftjoin").write_text(repr(out))
    if out and out[0][0] < 0:
        b = merge(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("shaftjoin.txt").write_text(compact(b[: 2 * n]))
