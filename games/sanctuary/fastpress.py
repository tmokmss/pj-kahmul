from fastjoin import a
from fastsafe import Path, ThreadPoolExecutor, ast, change, compact, rows, run

seed = change(ast.literal_eval(Path(".local/fastsafe").read_text())[0][-1])


def adjust(c):
    i, j, k = c
    b = seed[: 2 * 6680]
    for n in range(i, i + j):
        b[2 * n] &= 127
    for n in range(6530, 6578):
        b[2 * n] &= ~64
    for n in range(6530, 6578):
        b[2 * (n + k)] |= seed[2 * n] & 64
    return b


def finish(c, t, w):
    b = adjust(c)[: 2 * t] + a[2 * 6681 :]
    if w == 10:
        b[2 * t + 1] = 2
    return b


def test(c):
    b = adjust(c)
    r = next((z for z in rows(run(b)) if z[16] == 501), None)
    if r is None:
        return
    t = r[0]
    z = next(rows(run(finish(c, t, r[11]), False)))
    return -int(z[1] == 91), z[2] if z[1] == 91 else -z[2], z[1], t, r[11], c


if __name__ == "__main__":
    cases = [
        (i, j, k)
        for i in range(6481, 6638, 4)
        for j in (1, 5, 9, 13)
        for k in (-2, -1, 0, 1, 2)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    from collections import Counter

    print(Counter(z[2] for z in out), out[:2])
    Path(".local/fastpress").write_text(repr(out))
    if out[0][0] < 0:
        t, w, c = out[0][-3:]
        b = finish(c, t, w)
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("fastpress.txt").write_text(compact(b[: 2 * t]))
