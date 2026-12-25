from backclear import Counter, Path, ThreadPoolExecutor, compact, encode, rows, run

base = encode(Path("backclear.txt").read_text())


def save(c):
    t, k = c
    b = bytearray(base)
    for n in range(t, t + k):
        b[2 * n] &= 127
    return b


def test(c):
    r = next(rows(run(save(c), False)))
    return r[1], r[2], -r[7], c


if __name__ == "__main__":
    cases = [
        (t, k)
        for t in [
            *range(4828, 4850),
            *range(4886, 4910),
            *range(5452, 5458),
            *range(5508, 5519),
            *range(5873, 5879),
        ]
        for k in range(1, 15)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    wins = [z for z in out if z[0] == 91]
    print(len(out), Counter(z[0] for z in out), Counter(z[1] for z in wins), wins[:1])
    Path(".local/backsave").write_text(repr(out))
    if wins and wins[0][1] < 6811:
        b = save(wins[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("backsave.txt").write_text(compact(b[: 2 * t]))
