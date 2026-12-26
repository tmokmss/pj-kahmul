import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlyeighth import k, keyboard, rows, run, volley
from volleyfinishcheck import fast


def window(q):
    shift, press, final = q
    w = volley((11155 + shift, 8, 3, 128))
    for i in (11684, 11703):
        w[2 * i] &= 127
        w[2 * i + 1] &= 127
        w[2 * (i + press)] |= 128
        w[2 * (i + press) + 1] |= 128
    w[2 * (17687 + k) + 1] &= 254
    w[2 * (17683 + k + final) + 1] |= 1
    assert keyboard(w) == w
    return bytes(w)


def test(q):
    v = window(q)
    return [q, next(rows(run(v, False)))[:17]]


if __name__ == "__main__":
    assert window((0, 0, 0))[: len(fast)] == fast
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, product(range(-2, 3), repeat=3)))
    print(
        len(out),
        sum(r[1] == 91 for q, r in out),
        [q for q, r in out if r[1:3] == [91, 5787]],
    )
    Path("volleywindow.json").write_text(json.dumps(out) + "\n")
