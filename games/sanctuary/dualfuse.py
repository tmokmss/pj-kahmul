from lower import Path, ThreadPoolExecutor, encode, rows, run

a = encode(Path("lastdash.txt").read_text())


def fire(c):
    i, j = c
    b = bytearray(a)
    b[2 * 4934] &= 127
    b[2 * 4975] &= 127
    b[2 * i] |= 128
    b[2 * j] |= 128
    return b


def test(c):
    b = fire(c)
    r = next(rows(run(b[:9950], False)))
    if "322,672,200,968,2 " in r[-1] and r[7]:
        return -r[7], r[14], c


if __name__ == "__main__":
    cases = [(i, j) for i in range(4926, 4950) for j in range(i + 2, 4976)]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/dualfuse").write_text(repr(out))
