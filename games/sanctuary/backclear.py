from ast import literal_eval

from backdash import Counter, Path, ThreadPoolExecutor, dash, rows, run
from run import encode
from select_run import compact


def clear(c):
    z, n = c
    b = dash(z)
    for i in range(6634, 6643):
        b[2 * i] = (b[2 * i] & ~3) | int(i >= 6638 + n)
    return b + encode(".240")


def test(c):
    r = next(rows(run(clear(c), False)))
    return r[1], r[2], -r[7], r[16], c


if __name__ == "__main__":
    cases = [
        (z[-1], n)
        for z in literal_eval(Path(".local/backdash").read_text())
        if z[0] <= 3 and z[1] == 1 and z[2] <= -35
        for n in (-2, -1, 0, 1)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    wins = [z for z in out if z[0] == 91]
    print(
        len(out),
        Counter(z[0] for z in out),
        Counter(z[3] for z in out if z[0] == 87),
        wins[:1],
    )
    Path(".local/backclear").write_text(repr(out))
    if wins:
        b = clear(wins[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("backclear.txt").write_text(compact(b[: 2 * t]))
