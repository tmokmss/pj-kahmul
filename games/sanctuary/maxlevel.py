from ledges import Path, ThreadPoolExecutor, encode, full, rows, run

base = full()


def grab(c):
    s, j, k = c
    b = base[: 2 * 4965] + encode(f"l{j - 4965} lj{k} l lj60")
    b = bytearray(b)
    b[2 * 4966 + 1] = 1
    b[2 * s] |= 128
    return b


def test(c):
    b = grab(c)
    r = next(rows(run(b, False)))
    return -r[12], -r[13], r[3] // 512, r[4] // 512, r[7], r[14], c


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            pool.map(
                test,
                [
                    (s, j, k)
                    for s in range(4970, 4989)
                    for j in range(4974, 4996)
                    for k in (4, 8, 12)
                ],
            )
        )
    print(out[:4], sum(z[0] == -3 for z in out))
    Path(".local/maxlevel").write_text(repr(out))


def join():
    b = grab((4973, 4979, 8))[:9976] + base[9966:]
    b[9977] = 2
    return b
