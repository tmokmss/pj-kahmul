from fastheart import Path, ThreadPoolExecutor, base, compact, random, rows, run


def jump(c):
    i, n, j, k = c
    b = base.copy()
    for t in range(i, i + n):
        b[2 * t] |= 64
    for t in range(j, j + abs(k)):
        b[2 * t] = (b[2 * t] & ~3) | (1 if k < 0 else 2)
    return b + bytes(160)


def test(c):
    r = next(rows(run(jump(c), False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else r[15], -r[7], c


if __name__ == "__main__":
    g = random.Random(5712)
    cases = [
        (
            g.randint(11160, 11212),
            g.randint(1, 32),
            g.randint(11214, 11345),
            g.randint(-12, 12),
        )
        for _ in range(1600)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(z[0] < 0 for z in out), out[:3])
    Path(".local/fastjump").write_text(repr(out))
    if out[0][0] < 0:
        b = jump(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("fastjump.txt").write_text(compact(b[: 2 * t]))
