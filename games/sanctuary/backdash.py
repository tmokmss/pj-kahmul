from backsafe import Counter, Path, ThreadPoolExecutor, rows, run, safe

start = safe((6218, 6168, 6220, 4))


def dash(c):
    t, j, k, p = c
    b = bytearray(start)
    for n in range(t, t + j + k + 1):
        b[2 * n] = 1 | 64 * (n != t + j)
    if p:
        b[2 * 6266 + 1] = 2
        b[2 * p + 1] = 1
        for n in range(6266, p + 1):
            b[2 * n] &= 127
    return b


def test(c):
    r = next(rows(run(dash(c)[:12732], False)))
    return abs(r[3] // 512 - 168), r[12], -r[7], r[4] // 512, c


if __name__ == "__main__":
    cases = [
        (t, j, k, p)
        for t in range(6270, 6310, 2)
        for j in (1, 3, 5, 8)
        for k in range(8, 26)
        for p in (6290,)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    good = [z for z in out if z[0] <= 3 and z[1] == 1 and z[2] <= -35]
    print(len(out), Counter(z[1] for z in out), len(good), out[:2])
    Path(".local/backdash").write_text(repr(out))
