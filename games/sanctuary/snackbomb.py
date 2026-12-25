from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from select_run import compact
from snackalign import align


def bomb(c):
    z, start, period, shots = c
    b = align(z)
    d = z[1] - 3591
    for i in range(-33, 0):
        t = 2 * (5535 + d + i)
        b[t] = (b[t] & 127) | (128 if i >= start and (i - start) % period == 0 else 0)
    for i in range(9):
        t = 2 * (5860 + d + i)
        b[t] = (b[t] & 127) | (128 if i % 2 == 0 and 2 <= i <= shots * 2 else 0)
    return b


def test(c):
    b = bomb(c)
    r = next(rows(run(b[: 2 * (6356 + c[0][1] - 3591)], False)))
    if r[7] and r[3] <= 180 * 512:
        e = next(rows(run(b, False)))
        return -e[1], e[2], -r[7], r[2], r[3] // 512, c


if __name__ == "__main__":
    cases = literal_eval(Path(".local/snackroute").read_text())
    unique = {}
    for z in cases:
        if z[2] != 1:
            continue
        r = next(rows(run(align(z)[: 2 * (1944 + z[1] - 33)], False)))
        unique.setdefault((r[3], r[4], r[5], r[6], r[7], r[14], r[-1]), z)
    cases = list(
        product(list(unique.values())[:8], range(-24, -8), range(2, 6), range(1, 5))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(unique), len(cases), len(out), Counter(z[0] for z in out), out[:1])
    Path(".local/snackbomb").write_text(repr(out))
    if out:
        b = bomb(out[0][-1])
        end = next(
            (r[0] for r in rows(run(b)) if r[1] == 91), 6356 + out[0][-1][0][1] - 3591
        )
        Path("snackbomb.txt").write_text(compact(b[: 2 * end]))
