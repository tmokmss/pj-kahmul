import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastmargin import best
from run import rows, run
from select_run import compact


def fire(c):
    t, n, drop = c
    v = bytearray(best) + bytes(100)
    for i in range(5970 - 2 * drop, 5970):
        v[2 * i] &= 127
    for i in range(t, t + 6 * n, 6):
        v[2 * i] |= 132
    return v


def test(c):
    v = fire(c)
    r = next(rows(run(v[:12378], False)))
    if r[16] != 501:
        return
    death = next(x[0] for x in rows(run(v[:12378])) if x[16] == 501)
    e = next(rows(run(v[: 2 * death] + v[12378:], False)))
    return -e[1], e[2], death, c


if __name__ == "__main__":
    cases = [
        (t, n, d)
        for t, n, d in product(range(5971, 6030), range(6), range(4))
        if (n or t == 5971) and t + 6 * (n - 1) < 6030
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(r[0] == -91 for r in out), out[:3])
    Path(".local/blastshot").write_text(json.dumps(out))
    if out and out[0][0] == -91 and out[0][1] < 6405:
        v = fire(out[0][-1])
        v = v[: 2 * out[0][2]] + v[12378:]
        n = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("blastshot.txt").write_text(compact(v[: 2 * n]))
