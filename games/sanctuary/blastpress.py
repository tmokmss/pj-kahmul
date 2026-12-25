import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastcheck import best
from run import rows, run
from select_run import compact


def move(c):
    end, d, brake = c
    t = 6066 - d
    return (
        best[:11996]
        + bytes([65, 0]) * (end - 5998)
        + bytes([1, 0]) * (t - brake - end)
        + bytes(2 * brake)
        + best[12132:]
        + bytes(120)
    )


def test(c):
    v = move(c)
    r = next(rows(run(v[: 2 * (6071 - c[1])], False)))
    if r[16] != 101:
        return
    a = next(rows(run(v, False)))
    return -a[1], a[2], a[7], r[3:7], c


if __name__ == "__main__":
    cases = [
        (j, d, b)
        for j, d, b in product(range(5999, 6034), range(1, 34), range(9))
        if j + b <= 6066 - d and abs(j - 5998 - d) <= 5
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(r[0] == -91 for r in out), out[:3])
    Path(".local/blastpress").write_text(json.dumps(out))
    if out and out[0][0] == -91 and out[0][1] < 6441:
        v = move(out[0][-1])
        n = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("blastpress.txt").write_text(compact(v[: 2 * n]))
