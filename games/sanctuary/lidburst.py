from itertools import product

from lid import encode, keyboard, v
from lidlast import Path, ThreadPoolExecutor, compact, json, last, rows, run


def burst(c):
    mode, start, n, period = c
    b = last((10430, 0, 10662)) if mode else v + bytes(240)
    for i in reversed(range(start, start + n * period, period)):
        k = 2 * (i + 7 * mode)
        b[k] |= 32
        b[k + 1] |= 16
        b[k + 2] |= 160
        b[k + 3] |= 144
        b[k + 4 : k + 4] = encode(". e")
        b[k + 2 : k + 2] = encode(". e")
    assert keyboard(b) == b
    return b


def test(c):
    p = next(rows(run(burst(c), False)))
    return -p[1], p[2], p[15], c


if __name__ == "__main__":
    cases = [
        c
        for c in product([0, 1], range(10614, 10654), range(1, 21), [2, 4, 6, 8])
        if c[1] + (c[2] - 1) * c[3] < 10654 and (c[2] > 1 or c[3] == 2)
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(x[0] == -91 for x in out), out[:3])
    Path(".local/lidburst").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][1] < 6378:
        b = burst(out[0][-1])
        t = next(p[0] for p in rows(run(b)) if p[1] == 91)
        Path("lidburst.txt").write_text(compact(b[: 2 * t]))
