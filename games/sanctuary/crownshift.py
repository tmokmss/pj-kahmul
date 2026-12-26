from itertools import product

from crownlink import Path, ThreadPoolExecutor, compact, json, keyboard, link, rows, run

data = json.loads(Path("crownlink-search.json").read_text())
sources = [data[-1][2], data[0][2], data[40][2]]


def shift(c):
    k, i, n, d = c
    row = sources[k]
    b = bytearray(link(row))
    t = row[2][0]
    b[2 * t + 1] |= 1
    for j in range(t + i, t + i + n):
        b[2 * j] = b[2 * j] & 252 | d
    return b


def test(c):
    b = shift(c)
    r = next(rows(run(b, False)))
    return [-r[1], r[2], c, r[:19]]


if __name__ == "__main__":
    jobs = list(product(range(3), range(61), range(1, 6), [0, 1, 2]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(r[0] == -91 for r in out), out[:1])
    Path("crownshift-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        b = shift(out[0][2])
        assert keyboard(b) == b
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("crownshift.txt").write_text(compact(b[: 2 * t]))
