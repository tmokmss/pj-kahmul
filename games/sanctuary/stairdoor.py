import ast

from stairrun import Path, ThreadPoolExecutor, a, encode, rows, run, sprint

src = a[:14902] + sprint((3, 13, 34, 1, 18))[:220] + encode("rf297")


def go(c):
    case, t = c
    return src + sprint(case)[: 2 * t] + encode("r80")


def test(c):
    b = go(c)
    r = next(rows(run(b[: 2 * (7858 + 110)], False)))
    if r[3] >= 550 * 512 and r[4] >= 91 * 512:
        q = next(
            (
                r
                for r in rows(run(b[: 2 * (7858 + 118)]))
                if r[0] >= 7950 and r[3] > 554 * 512 and r[10] & 8
            ),
            None,
        )
        if q:
            b = b[: 2 * q[0]] + encode("d .35")
            if next(rows(run(b, False)))[1] == 87:
                return q[0] - 7858 + 1, c


if __name__ == "__main__":
    cases = [
        (z[-1], t)
        for z in ast.literal_eval(Path(".local/stair7829").read_text())
        if -z[0] >= 545 * 512
        for t in range(84, 110, 4)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/stairdoor").write_text(repr(out))
