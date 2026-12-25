from pressdoor import Path, ThreadPoolExecutor, a, encode, rows, run


def fly(c):
    i, j, k = c
    return a[: 2 * i] + encode(f"rj{j} r{k} rj50 r30")


def test(c):
    r = next(rows(run(fly(c)[: 2 * (c[0] + c[1] + c[2] + 33)], False)))
    if r[3] > 195 * 512:
        return -r[5], -r[3], r[2], c


if __name__ == "__main__":
    cases = [
        (i, j, k)
        for i in range(7287, 7319, 2)
        for j in range(1, 11)
        for k in range(1, 16)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] == -1535 for z in out), out[:2])
    Path(".local/doorheight").write_text(repr(out))
