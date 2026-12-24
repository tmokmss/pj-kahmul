import ast

from fastwall import Path, ThreadPoolExecutor, a, rows, run, travel
from select_run import compact


def join(z):
    i = z[0] + 1944
    return travel(z[-1])[: 2 * i] + a[2 * 5703 :]


def test(z):
    b = join(z)
    r = next(rows(run(b, False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else -r[2], r[1], r[7], z


if __name__ == "__main__":
    cases = [
        z for z in ast.literal_eval(Path(".local/fastwall").read_text()) if z[1] <= 455
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    from collections import Counter

    print(Counter(z[2] for z in out), out[:2])
    Path(".local/fastjoin").write_text(repr(out))
    if out[0][0] < 0:
        b = join(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("fastjoin.txt").write_text(compact(b[: 2 * t]))
