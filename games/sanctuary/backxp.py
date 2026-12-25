from backjoin import Counter, Path, ThreadPoolExecutor, ast, join, rows, run


def delay(c):
    z, n = c
    b = bytearray(join(z))
    t = 4871 + z[0] - 2859
    b[2 * (t + n) + 1], b[2 * t + 1] = b[2 * t + 1], 0
    return b


def test(c):
    r = next(rows(run(delay(c), False)))
    return r[1], r[2], -r[7], c


if __name__ == "__main__":
    cases = [
        (z[-1], n)
        for z in ast.literal_eval(Path(".local/backjoin").read_text())
        if z[1] > 3800
        for n in (6, 10, 16, 20, 26, 30)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[0] for z in out), [z for z in out if z[0] == 91][:1])
    Path(".local/backxp").write_text(repr(out))
