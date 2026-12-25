from eyepulse import Counter, Path, ThreadPoolExecutor, rows, run, turn


def test(c):
    b = turn(c)
    r = next(rows(run(b[:19896], False)))
    if r[16] == 222:
        probe = b[:19896] + bytearray([0, 0, 0, 0, 0, 1])
        trace = [x for x in rows(run(probe)) if x[0] >= 9859]
        assert trace[-1][11] == 10
        return (
            -trace[-1][14],
            next(x[0] for x in trace if x[16] == 222),
            c,
        )


if __name__ == "__main__":
    cases = [
        (p, q, d, 9858, 4, 1, s)
        for p in range(9858, 9900)
        for q in range(9902, 9948, 2)
        for d, s in [(0, 0), (1, 3), (0, 2), (1, 1)]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(x for x in pool.map(test, cases) if x)
    print(len(cases), len(out), Counter(z[0] for z in out), out[:2])
    Path(".local/eyestock").write_text(repr(out))
