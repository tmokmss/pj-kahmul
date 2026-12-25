from itertools import product

from elbowglide import (
    Path,
    ThreadPoolExecutor,
    encode,
    glide,
    json,
    keyboard,
    rows,
    run,
)

paths = sorted(
    (
        (-d, c)
        for _, d, c, p in json.loads(Path("elbowglide-search.json").read_text())
        if p[8] >= 2
    )
)


def shelf(c):
    k, i, h, n = c
    g, path = paths[k]
    b = bytearray(glide(path))
    for j in range(1462, 1473):
        key = (
            "rs"
            if j < i
            else "rjs"
            if j < i + h
            else "djs"
            if j == i + h + n + 1
            else "ls"
        )
        b[2 * (j + g) : 2 * (j + g + 1)] = keyboard(encode(key))
    return b


def test(c):
    b = shelf(c)
    g = paths[c[0]][0]
    p = next(rows(run(b[: 2 * (1490 + g)], False)))
    if p[4] != 1520 * 512 or p[5] != 1535:
        return
    q = next(rows(run(b[: 2 * (2070 + g)], False)))
    return [-q[1], q[2], c, p[:15], q[:15]]


if __name__ == "__main__":
    jobs = list(product(range(50), range(1462, 1467), range(1, 5), range(3)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -81 for r in out), out[:1])
    Path("elbowshelf-search.json").write_text(json.dumps(out) + "\n")
