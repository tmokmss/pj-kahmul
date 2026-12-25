import ast

from capkick import Counter, Path, ThreadPoolExecutor, a, move, rows, run
from select_run import compact


def make(c):
    case, t = c
    return move(case)[:1500] + a[2 * t :]


def check(c):
    r = next(rows(run(make(c), False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else -r[2], r[1], c


if __name__ == "__main__":
    cases = [
        (z[-1], t)
        for z in ast.literal_eval(Path(".local/capkick").read_text())
        if z[0] <= 240 and z[1] <= -510
        for t in range(756, 775)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(check, cases))
    print(len(out), Counter(z[2] for z in out), out[:3])
    Path(".local/kickjoin").write_text(repr(out))
    if out[0][0] < 0 and out[0][1] < 6910:
        b = make(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("kickjoin.txt").write_text(compact(b[: 2 * n]))
