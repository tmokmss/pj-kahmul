import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archrange import fire
from keymap import keyboard
from run import rows, run


def dash(q, shot=(0, 9192, 9196)):
    n, d, left = q
    z = fire(shot)
    v = bytearray(
        z[: 2 * (9417 - n - d)]
        + z[2 * 9417 : 2 * 9427]
        + z[2 * 9427 : 2 * (9427 + d)]
        + z[2 * 9427 :]
    )
    for i in range(9360, 9427 - n - d):
        a = 2 * i
        v[a] = (v[a] & 254) | (i >= left)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    z = dash(q)
    a = list(rows(run(z[: 2 * 9730]).split("@ 9400 ", 1)[1]))
    blast = next(r for r in a if r[2] == 2838)
    rel = next(r for r in a if r[0] == 9463 - q[0])
    end = next(r for r in a if r[0] == 9720 - q[0])
    return [q, blast[3:10], rel[3:10], end[3:15]]


if __name__ == "__main__":
    assert dash((0, 0, 9395)) == fire((0, 9192, 9196))
    jobs = list(product(range(3, 10), range(1, 9), range(9389, 9411)))
    with ThreadPoolExecutor(3) as pool:
        out = list(pool.map(test, jobs))
    Path("archdash-search.json").write_text(json.dumps(out) + "\n")
    print(
        len(out),
        sum(b[4] == 47 for q, b, r, e in out),
        sum(e[4] == 39 and e[0] < 680 * 512 for q, b, r, e in out),
    )
