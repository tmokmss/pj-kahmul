from eyeorigin import Counter, Path, ThreadPoolExecutor, build, score


def shift(c):
    k, t, n, a = c
    b = build(k)
    for i in range(t, t + n):
        b[2 * i] = (b[2 * i] & ~3) | 2
    for i in range(9948, a):
        b[2 * i] &= 127
    return b


def test(c):
    return *score(shift(c)), c


if __name__ == "__main__":
    cases = [
        (k, t, n, a)
        for k in (141, 143, 145)
        for t in range(9491, 9520)
        for n in range(1, 9)
        for a in (9948, 10191)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(Counter(z[:2] for z in out), out[:2], min(out, key=lambda z: z[2]))
    Path(".local/eyepixel").write_text(repr(out))
