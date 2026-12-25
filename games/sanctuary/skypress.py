from select_run import compact
from skyback import Path, ThreadPoolExecutor, back, encode, random, rows, run

src = back((53, 4, 63, 33))
a = encode(Path("preweapon.txt").read_text())


def strike(c):
    i, j, k = c
    b = bytearray(src[: 2 * i] + a[2 * 6413 : 2 * 6600])
    for n in range(i + 6, i + 164):
        if b[n * 2 + 1] == 0:
            b[n * 2] |= 128
        if j <= n - i < k and b[n * 2 + 1] == 0:
            b[n * 2] &= 127
    return b


def test(c):
    b = strike(c)
    r = next(rows(run(b[: 2 * 6630], False)))
    if r[16] == 501:
        z = next(r for r in rows(run(b)) if r[16] == 501)
        return z[2], -z[7], z[0], z[11], c


if __name__ == "__main__":
    g = random.Random(798)
    cases = [(i, 0, 0) for i in range(6473, 6488)] + [
        (g.randrange(6473, 6488), g.randint(6, 65), g.randint(66, 100))
        for _ in range(340)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:2])
    Path(".local/skypress").write_text(repr(out))
    if out:
        t = out[0][2]
        Path("skypress.txt").write_text(compact(strike(out[0][-1])[: 2 * t]))
