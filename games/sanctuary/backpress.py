from ast import literal_eval

from backfall import Counter, Path, ThreadPoolExecutor, rows, run, wait
from select_run import compact

opts = [z[-1] for z in literal_eval(Path(".local/backfall").read_text()) if z[4] == 510]


def retreat(c):
    i, p, q = c
    b = wait(opts[i])
    for n in range(6608 - 21, 6680 - 21):
        b[2 * n] = (b[2 * n] & ~3) | (
            2 if n < 6651 - 21 + p else 1 if n >= 6659 - 21 + q else 0
        )
    return b


def test(c):
    r = next(rows(run(retreat(c), False)))
    return r[1], r[2], -r[7], r[16], c


if __name__ == "__main__":
    cases = [
        (i, p, q)
        for i in range(0, len(opts), 6)
        for p in range(-3, 4)
        for q in range(-3, 4)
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
    Path(".local/backpress").write_text(repr(out))
    if wins:
        Path("backpress.txt").write_text(compact(retreat(wins[0][-1])))
