import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from lid import compact, encode, keyboard, rows, run

v = bytearray(encode(Path("lidburst.txt").read_text()))


def attack(c):
    start, n, period = c
    b = v[: 2 * 6170]
    for i in reversed(range(start, start + n * period, period)):
        for t in [i + 1, i]:
            j = t * 2
            b[j] |= 164
            b[j + 1] |= 144
            b[j + 2 : j + 2] = encode("jo ejo" if b[j] & 64 else ". e")
    assert keyboard(b) == b
    return b


def test(c):
    b = attack(c)
    p = next(rows(run(b, False)))
    if p[16] != 501 or p[2] > 3919:
        return
    a = list(rows(run(b)))
    t = next(r[0] for r in a if r[16] == 501)
    q = next(rows(run(b[: 2 * t] + v[12340:] + bytes(300), False)))
    return -q[1], q[2], a[t][2], t, c


if __name__ == "__main__":
    cases = [
        x
        for x in product(
            range(6022, 6154, 4), [1, 3, 6, 9, 12, 18, 24, 32, 40, 50, 60], [2, 4, 6]
        )
        if x[0] + (x[1] - 1) * x[2] < 6160
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        Counter(x[0] for x in out),
        out[:2],
        sorted(out, key=lambda x: x[2])[:2],
    )
    Path("lidpress-cases.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 6370:
        _, _, _, t, c = out[0]
        b = attack(c)[: 2 * t] + v[12340:] + bytes(300)
        end = next(p[0] for p in rows(run(b)) if p[1] == 91)
        Path("lidpress.txt").write_text(compact(b[: 2 * end]))
