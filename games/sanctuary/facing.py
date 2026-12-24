from itertools import product

from leftfire import Path, ThreadPoolExecutor, build, compact, rows, run


def test(c):
    r = next(rows(run(build(c), False)))
    if r[1] == 91:
        return r[2], -r[7], c


if __name__ == "__main__":
    cases = [
        (t, j, n, 11719, 2)
        for t, j, n in product(range(11610, 11644), range(1, 13), range(1, 4))
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:6])
    Path(".local/facing").write_text(repr(out))
    b = build(out[0][2])
    stop = next(r[0] for r in rows(run(b)) if r[1] == 91)
    Path(".local/facewin").write_text(compact(b[: 2 * stop]))
