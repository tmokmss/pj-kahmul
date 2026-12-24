from fastpress import Path, ThreadPoolExecutor, rows, run, seed


def fight(c):
    i, n, t = c
    b = seed.copy()
    for x in range(i, i + n, 2):
        b[2 * x] |= 128
    for x in range(10125, 10140):
        b[2 * x + 1] = 0
    b[2 * t + 1] = 2
    return b


def test(c):
    b = fight(c)
    r = next(rows(run(b[: 2 * 10204], False)))
    if r[15] <= 20 or r[16] in (221, 222):
        q = next(rows(run(b, False)))
        return (
            -int(q[1] == 91),
            abs(r[17] // 512 - 372),
            r[15],
            q[2] if q[1] == 91 else -q[2],
            c,
        )


if __name__ == "__main__":
    cases = [
        (i, n, t)
        for i in range(10037, 10060, 2)
        for n in range(4, 10076 - i, 2)
        for t in (10125, 10127, 10129, 10131, 10133, 10135)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] < 0 for z in out), out[:2])
    Path(".local/fastsecond").write_text(repr(out))
