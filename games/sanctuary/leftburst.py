from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from leftmirror import mirror
from run import rows, run
from select_run import compact


def burst(c):
    k, d, t, mode, side = c
    b = mirror((10405, k, d))
    b[20680 + 1] = 2
    b[21100 + 1] = 1
    for i in range(t, 11072):
        off = i - t
        b[2 * i] = (1 if off < side else 0) | (128 if not off % 2 else 0)
        b[2 * i + 1] = (
            (1 if off % 4 == 0 else 2 if off % 4 == 2 else 0)
            if mode and off < 28
            else int(off == 0) + 2 * int(off == 28 and not mode)
        )
    return b


def test(c):
    b = burst(c)
    r = next(rows(run(b, False)))
    return -r[1], r[15], r[2], r[7], c


if __name__ == "__main__":
    cases = list(
        product(
            [111, 112, 113],
            [-7, -6, -5, -4],
            range(10978, 10997),
            range(2),
            [6, 12, 22, 40],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(cases), sum(z[0] == -91 for z in out), out[:1])
    Path(".local/leftburst").write_text(repr(out))
    b = burst(out[0][-1])
    end = next((r[0] for r in rows(run(b)) if r[1] == 91), len(b) // 2)
    Path("leftburst.txt").write_text(compact(b[: 2 * end]))
