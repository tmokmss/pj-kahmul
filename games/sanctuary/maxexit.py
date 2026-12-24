from maxpress import Path, ThreadPoolExecutor, encode, rows, run, shoot
from shaft import a

data = shoot((6572, 1, 6616, 7, 4, 27))


def escape(c):
    i, n, j = c
    return data + encode(f"uf{i} rf{n} f{j} l55 f136")


def test(c):
    r = next(rows(run(escape(c), False)))
    if r[1] == 85:
        return r[2], -r[7], c


if __name__ == "__main__":
    cases = [
        (i, n, j)
        for i in range(5, 84, 5)
        for n in (26, 34, 43)
        for j in range(105 - i - n, 161 - i - n, 4)
        if j > 0
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:4])
    Path(".local/maxexit").write_text(repr(out))


def ball():
    b = escape((70, 43, 8))
    t = next(r[0] for r in rows(run(b)) if r[1] == 85)
    return b[: 2 * t] + a[2 * 7027 :]
