from earlyeye import Counter, Path, ThreadPoolExecutor, place, rows, run


def turn(c):
    p, q, d, t, h, k, s = c
    b = place((9951, p, q, 0, 100, d))
    for n in range(t, 9948):
        if (n - t + s) % h < k:
            b[2 * n] = (b[2 * n] & 128) | 1
    return b


def test(c):
    r = next(rows(run(turn(c)[:19896], False)))
    return -int(r[16] in (220, 221, 222)), r[15], r[16], r[14], c


if __name__ == "__main__":
    cases = [
        (p, q, d, t, h, k, s)
        for p, q in [(9858, 9947), (9866, 9946), (9862, 9942)]
        for d in range(2)
        for t in (9858, 9868, 9888, 9900)
        for h in (2, 4, 6, 8)
        for k in range(1, h)
        for s in range(h)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[2] for z in out), out[:3])
    Path(".local/eyepulse").write_text(repr(out))
