import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from detach import encode, keyboard, off, on, rows, run
from detachwing import v


def burst(n):
    return (
        keyboard(encode("lj")) * (n - 1)
        + keyboard(encode("lji"))
        + off
        + encode("l")
        + keyboard(encode("li"))
        + on
    )


def runup(c):
    h, n, t, g, m, k = c
    return (
        v[: 2 * 3417]
        + keyboard(encode("lj")) * h
        + encode("l")
        + burst(n)
        + encode("l") * t
        + keyboard(encode("lj")) * g
        + encode("l")
        + burst(m)
        + encode("l") * k
        + keyboard(encode("lj60"))
    )


def test(c):
    b = runup(c)
    j = len(b) // 2 - 60
    r = next(rows(run(b[: 2 * j], False)))
    if not (
        r[7] == 40 and r[3] in range(1120000, 1159000) and r[4] <= 74800 and r[8] == 50
    ):
        return
    a = list(rows(run(b)))
    p = next((p for p in a[j + 1 :] if p[10] & 8 and p[3] < 1072000), None)
    if p:
        return [p[2], p[3], p[4], p[5], p[0], c]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        cases = list(
            product([1], range(5, 12), range(6, 10), [0], range(36, 51), range(17, 25))
        )
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:4])
    Path("detachledge.json").write_text(json.dumps(out) + "\n")
