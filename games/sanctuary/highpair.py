from longpair import Path, ThreadPoolExecutor, a, encode, random, re, rows, run


def build(c):
    i, j, k, l, t, d = c
    b = bytearray(a[: 2 * 3686] + encode(f"uj{i} l lj{j} l uj{k} l lj{l} l90"))
    b = b[: 2 * 3780]
    b[2 * (t - 3) + 1] = 2
    b[2 * t] |= 128
    b[2 * (t + d)] |= 128
    b[2 * (t + d + 1) + 1] = 1
    return b


def test(c):
    r = next(rows(run(build(c), False)))
    m = re.search("322,1648,56,([0-9]+),([0-9]+)", r[-1])
    if m and r[7]:
        return -int(m[2]), int(m[1]), -r[7], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(949)
    cases = []
    for _ in range(2100):
        i, j, k, l = (
            g.randint(10, 14),
            g.randint(8, 21),
            g.randint(3, 10),
            g.randint(5, 18),
        )
        t = 3689 + i + j + k + g.randint(1, 11)
        cases.append((i, j, k, l, t, g.randint(2, 6)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] == -2 for z in out), out[:3])
    Path(".local/highpair").write_text(repr(out))
