from backfire import Counter, Path, ThreadPoolExecutor, ast, fire, rows, run
from select_run import compact

options = [
    fire(x[-1])
    for x in ast.literal_eval(Path(".local/backfire").read_text())
    if x[0] == -3
]


def cover(c):
    i, t, k, d = c
    b = bytearray(options[i])
    for j in range(t, t + k):
        b[2 * j] = (b[2 * j] & ~140) | d | 128 * (j % 2 == 0)
    return b


def test(c):
    r = next(rows(run(cover(c), False)))
    return r[1], r[2], -r[7], c


if __name__ == "__main__":
    cases = [
        (i, t, k, d)
        for i in (0, 2, 4)
        for t in range(6089, 6123, 2)
        for k in range(2, 26, 2)
        for d in (0, 8)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    wins = [z for z in out if z[0] == 91]
    print(len(out), Counter(z[0] for z in out), wins[:1])
    Path(".local/backchest").write_text(repr(out))
    if wins:
        Path("backchest.txt").write_text(compact(cover(wins[0][-1])))
