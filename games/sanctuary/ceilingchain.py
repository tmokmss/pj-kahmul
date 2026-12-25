from itertools import product

from ceilingcheck import Counter, Path, ThreadPoolExecutor, best, encode, rows, run


def jump(c):
    h, g, k = c
    first = encode("rjsi . e") + best[2 * 2095 : 2 * (2095 + h)] + encode(f"r{g}")
    second = encode("rjsi . e") + best[2 * 2155 : 2 * (2155 + k)] + encode("r30")
    return (best[:4186] + first + second)[: 2 * 2209]


def test(c):
    b = jump(c)
    r = next(rows(run(b, False)))
    if r[2] == 1446 and r[7] >= 40 and r[10] & 8:
        z = next(rows(run(b + best[4410:], False)))
        return -r[3], r[5], r[8], z[1], z[2], c


if __name__ == "__main__":
    cases = list(product(range(42, 51), range(4, 13), range(36, 51)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        sum(-x[0] > 1274.44 * 512 for x in out),
        Counter(x[3] for x in out),
        out[:2],
    )
    Path(".local/ceilingchain").write_text(repr(out))
