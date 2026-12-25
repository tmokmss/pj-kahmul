from skyturn import Path, ThreadPoolExecutor, encode, move, random, rows, run

src = move((5993, 5, 18, 26, 16, 37)) + encode("d f101")


def back(c):
    i, j, k, l = c
    b = src + encode(f"lf{i} ljf{j} lf{k} ljf{l} lf320")
    return b[: 2 * (len(src) // 2 + 315)]


def test(c):
    r = next(rows(run(back(c), False)))
    if r[7]:
        return r[3] // 512, -r[7], r[4] // 512, r[2], r[16], c


if __name__ == "__main__":
    g = random.Random(8901)
    cases = [
        (g.randint(21, 63), g.randint(4, 48), g.randint(4, 103), g.randint(4, 50))
        for _ in range(1200)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[4] == 101 and z[1] <= -35 for z in out), out[:3])
    Path(".local/skyback").write_text(repr(out))
