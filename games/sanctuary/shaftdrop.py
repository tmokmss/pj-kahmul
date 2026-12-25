import random

from lower import Path, ThreadPoolExecutor, encode, rows, run

a = encode(Path("entrymatch.txt").read_text())


def dive(c):
    t, i, j, k = c
    b = bytearray(a[: 2 * t] + encode(f"r djf{i} l ljf{j} lf{k} ljf4 l ljf50 lf100"))
    b[2 * t + 1] = 2
    b[2 * (t + i + 2) + 1] = 1
    return b


def test(c):
    b = dive(c)
    r = next(rows(run(b[: 2 * 4416], False)))
    if r[7] and "900," in r[-1][:26]:
        return r[2], -r[7], r[12], r[3], r[4], c


if __name__ == "__main__":
    g = random.Random(910)
    cases = [
        (g.randint(4242, 4256), g.randint(12, 28), g.randint(16, 48), g.randint(1, 46))
        for _ in range(1440)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] <= 2860 for z in out), out[:2])
    Path(".local/shaftdrop").write_text(repr(out))
