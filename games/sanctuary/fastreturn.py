from fastheart import Path, ThreadPoolExecutor, base, compact, random, rows, run
from run import encode


def back(c):
    i, j, k, l = c
    b = base.copy()
    b[2 * i : 2 * 6267] = encode(f"rf{j} lf{k} uf{6267 - i - j - k}")
    if l:
        b[2 * 6267 : 2 * (6267 + l)] = encode(f"uf{l}")
    return b


def test(c):
    b = back(c)
    r = next(rows(run(b[: 2 * 6476], False)))
    if r[7] > 28 and r[3] < 180 * 512:
        z = next(rows(run(b, False)))
        return (
            -int(z[1] == 91),
            z[2] if z[1] == 91 else -z[2],
            z[1],
            -r[7],
            r[3] // 512,
            c,
        )


if __name__ == "__main__":
    g = random.Random(938)
    cases = [
        (g.randint(6135, 6195), g.randint(1, 30), g.randint(1, 32), g.randint(0, 11))
        for _ in range(1600)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] < 0 for z in out), out[:2])
    Path(".local/fastreturn").write_text(repr(out))
    if out and out[0][0] < 0:
        b = back(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("fastreturn.txt").write_text(compact(b[: 2 * t]))
