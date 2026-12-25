from stonecheck import Counter, Path, ThreadPoolExecutor, rows, run, win


def shift(n):
    b = bytearray(win)
    for t in range(9349, 9349 + n):
        b[2 * t] = 1
    return b


def test(n):
    b = shift(n)
    r = next(rows(run(b[:20556], False)))
    if r[16] != 311:
        return
    x = r[17] // 512
    t = 10278 + max(1, (r[17] - 56832) // 938 + 1) + 63 + 120
    q = next(rows(run(b[: 2 * t], False)))
    kills = sum(
        s.startswith("342,") and s.strip().endswith(",22") for s in q[-1].split("|")
    )
    return -int(q[16] in (400, 401)), -kills, x, -q[7], q[16], n


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, range(44, 241))))
    print(len(out), Counter(x[4] for x in out), out[:3])
    Path(".local/orbitshift").write_text(repr(out))
