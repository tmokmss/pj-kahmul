from backpress import Counter, Path, ThreadPoolExecutor, opts, retreat, rows, run
from select_run import compact


def guard(c):
    i, t, k, d = c
    b = retreat((i, 0, -1))
    for j in range(t, t + k):
        b[2 * j] = (b[2 * j] & ~140) | d | 128 * (j % 2 == 0)
    return b


def test(c):
    r = next(rows(run(guard(c), False)))
    return r[1], r[2], -r[7], r[16], c


if __name__ == "__main__":
    cases = [(i, 6090, 0, 0) for i in range(len(opts))] + [
        (i, t, k, d)
        for i in (0, 1, 2, 3)
        for t in range(6089, 6117, 2)
        for k in range(2, 26, 2)
        for d in (0, 8)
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
    Path(".local/backguard").write_text(repr(out))
    if wins:
        b = guard(wins[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("backguard.txt").write_text(compact(b[: 2 * t]))
