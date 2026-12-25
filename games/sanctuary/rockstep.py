from rockup import Path, ThreadPoolExecutor, base, encode, rows, run


def route(c):
    i, j, k, l = c
    b = base[:4496] + encode(
        f"rjf{i} r ujf{j} r rjf{k} r rjf{l} r rjf50 rf5 rjf3 r rjf22"
    )
    return b


def test(c):
    b = route(c)
    r = next(rows(run(b[:4690], False)))
    if r[7] >= 40 and r[0] == 2345:
        return -r[3], r[2], r[4] // 512, r[7], c


if __name__ == "__main__":
    cases = [
        (i, j, k, l)
        for i, j in [
            (11, 6),
            (13, 5),
            (15, 4),
            (17, 3),
            (19, 2),
            (9, 7),
            (7, 8),
            (5, 9),
            (3, 10),
        ]
        for k in range(14, 31)
        for l in range(1, 9)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(-z[0] >= 1512 * 512 for z in out), out[:2])
    Path(".local/rockstep").write_text(repr(out))
