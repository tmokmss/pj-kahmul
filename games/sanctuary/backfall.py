from backchest import Counter, Path, ThreadPoolExecutor, options, rows, run
from select_run import compact


def wait(c):
    i, t, k, d = c
    b = bytearray(options[i])
    for j in range(t, t + k):
        b[2 * j] = (b[2 * j] & ~3) | d
    return b


def test(c):
    r = next(rows(run(wait(c), False)))
    return r[1], r[2], -r[7], r[3] // 512, r[16], c


if __name__ == "__main__":
    cases = [
        (i, t, k, d)
        for i in (0, 2, 4)
        for t in range(6089, 6122, 3)
        for k in range(2, 34, 2)
        for d in (0, 2)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    wins = [z for z in out if z[0] == 91]
    print(
        len(out),
        Counter(z[0] for z in out),
        Counter(z[4] for z in out).most_common(6),
        wins[:1],
    )
    Path(".local/backfall").write_text(repr(out))
    if wins:
        Path("backfall.txt").write_text(compact(wait(wins[0][-1])))
