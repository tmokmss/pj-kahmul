from plungelink import Path, ThreadPoolExecutor, encode, json, rows, run

current = encode(Path("plungefast.txt").read_text())
choices = [9882, 9890, 9894, 9902, 9914, 9926, 9934, 9942, 9950, 9958, 9966]


def redirect(bits):
    b = bytearray(current[: 2 * 9982])
    for i, t in enumerate(choices):
        if bits >> i & 1:
            b[2 * t] = b[2 * t] & 251 | 8
    return b


def test(bits):
    b = redirect(bits)
    p = next(rows(run(b, False)))
    if p[16] != 501 or p[7] != 24:
        return
    a = rows(run(b).split("@ 9920 ", 1)[1])
    t = next(r[0] for r in a if r[16] == 501)
    return [t, bits, p[:15]]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, range(1 << len(choices)))))
    print(len(out), out[:2])
    Path("presscurly-search.json").write_text(json.dumps(out) + "\n")
