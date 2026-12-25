from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from leftmirror import mirror
from run import rows, run
from select_run import compact


def pivot(c):
    d, t, s, k, swap = c
    b = mirror((10405, 112, d))
    if swap:
        b[20681] = 2
        b[21101] = 1
    for i in range(t, 11065):
        off = i - t
        b[2 * i] = (1 if off < s else 2 if off < s + k else 0) | (
            128 if not off % 2 else 0
        )
        b[2 * i + 1] = int(off == 0) + 2 * int(off == 28)
    return b


def test(c):
    r = next(rows(run(pivot(c), False)))
    return -r[1], r[15], r[2], r[7], c


if __name__ == "__main__":
    cases = list(
        product(
            [-6, -4, 0, 2], range(10980, 10996), range(1, 12, 2), range(1, 4), range(2)
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(cases), sum(z[0] == -91 for z in out), out[:1])
    Path(".local/leftpivot").write_text(repr(out))
    b = pivot(out[0][-1])
    end = next((r[0] for r in rows(run(b)) if r[1] == 91), len(b) // 2)
    Path("leftpivot.txt").write_text(compact(b[: 2 * end]))
