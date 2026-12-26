from itertools import product

from ridgeescape import Path, ThreadPoolExecutor, encode, json, rows, run


def slide(z, k, q):
    start, stop, back = q
    v = bytearray(z)
    for i in range(65, 136):
        a = 2 * (k + i)
        v[a] = (v[a] & 240) + (2 if start <= i < stop else 1 if i >= back else 0)
    return bytes(v)


def test(q):
    a = list(rows(run(slide(z, 9727, q)[:20100], seed=317048).split("@ 9820 ", 1)[1]))
    return [-a[-1][1], -a[-1][7], q, a[-1][:15]]


if __name__ == "__main__":
    z = encode(Path("ridgeescape.txt").read_text())
    with ThreadPoolExecutor(4) as pool:
        out = sorted(
            pool.map(test, product(range(73, 81), range(106, 114), range(121, 132)))
        )
    print(out[:2])
    Path("ridgefall-search.json").write_text(json.dumps(out) + "\n")
