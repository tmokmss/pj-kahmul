from midlane import Path, ThreadPoolExecutor, a, encode, random, re, rows, run


def fire(c):
    i, h, t, d = c
    b = bytearray(a[: 2 * i] + encode(f"uj{h} l lj92"))
    b = b[: 2 * 3780]
    b[2 * (t - 3) + 1] = 2
    b[2 * t] |= 128
    b[2 * (t + d)] |= 128
    b[2 * (t + d + 1) + 1] = 1
    return b


def test(c):
    r = next(rows(run(fire(c), False)))
    m = re.search("322,1648,56,([0-9]+),([0-9]+)", r[-1])
    if m and r[7]:
        return -int(m[2]), int(m[1]), -r[7], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = random.Random(997)
    cases = [
        (
            g.randint(3686, 3691),
            g.randint(10, 20),
            g.randint(3714, 3736),
            g.randint(2, 8),
        )
        for _ in range(1600)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] == -2 for z in out), out[:3])
    Path(".local/longpair").write_text(repr(out))
