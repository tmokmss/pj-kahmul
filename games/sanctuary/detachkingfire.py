from itertools import product

from detachkingalign import Path, ThreadPoolExecutor, align, compact, json, rows, run

cases = json.loads(Path("detachkingalign-search.json").read_text())


def firing(c):
    n, x, y = c
    route = cases[n][-1]
    b = align(route)
    points = [i for i in range(11286, route[0]) if b[2 * i] & 32]
    for i in [points[1], points[3]]:
        b[2 * i] |= 128
        b[2 * i + 1] |= 128
    for j, t in enumerate([x, y]):
        if t:
            i = points[1 + 2 * j] + t
            b[2 * i] &= 127
            b[2 * i + 1] &= 127
    return b


def test(c):
    b = firing(c)
    r = next(rows(run(b, False)))
    return [-r[1], r[2], c]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, product(range(len(cases)), [0, 1, 2], range(8))))
    print(len(out), sum(x[0] == -91 for x in out), out[:3])
    Path("detachkingfire-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("detachkingfire.txt").write_text(compact(firing(out[0][-1])))
