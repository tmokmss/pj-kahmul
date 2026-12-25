from itertools import product

from lidfinish import Path, ThreadPoolExecutor, compact, json, rows, run, wait

v = wait((12, 24, 152, 82)) + bytes(220)


def last(c):
    start, n, back = c
    b = v.copy()
    for i in range(start, start + n):
        b[2 * i] &= 127
        b[2 * i + 1] &= 127
    for i in range(10650, 10680):
        b[2 * i + 1] &= 252
    b[2 * back + 1] |= 2
    return b


def test(c):
    p = next(rows(run(last(c), False)))
    return -p[1], p[2], p[15], c


if __name__ == "__main__":
    cases = list(
        product(
            [10430, 10480, 10532, 10563, 10590], range(0, 30, 2), range(10650, 10676)
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(x[0] == -91 for x in out), out[:3])
    Path(".local/lidlast").write_text(json.dumps(out))
    if out[0][0] == -91:
        b = last(out[0][-1])
        t = next(p[0] for p in rows(run(b)) if p[1] == 91)
        Path("lidlast.txt").write_text(compact(b[: 2 * t]))
