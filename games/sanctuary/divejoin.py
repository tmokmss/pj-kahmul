import ast

from divepair import Path, ThreadPoolExecutor, dive, encode, rows, run
from select_run import compact

base = encode(Path("recenter.txt").read_text())


def join(c):
    z, d = c
    return dive(z) + base[2 * (760 + d) :]


def test(c):
    b = join(c)
    r = next(rows(run(b[: 2 * (1129 - c[1])], False)))
    if r[7] and r[12] == 2 and r[13] >= 41 and r[4] > 1300 * 512:
        t = next(rows(run(b, False)))
        return -int(t[1] == 91), t[2] if t[1] == 91 else -t[2], t[1], r[13], c


if __name__ == "__main__":
    cases = [
        (z[-1], d)
        for z in ast.literal_eval(Path(".local/divepair").read_text())
        for d in range(1, 11)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] < 0 for z in out), out[:2])
    Path(".local/divejoin").write_text(repr(out))
    if out and out[0][0] < 0:
        b = join(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("divejoin.txt").write_text(compact(b[: 2 * t]))
