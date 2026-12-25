from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from leftjoin import prefix
from leftorbit import score
from run import encode, rows, run
from select_run import compact


def skip(c):
    t, k, j, d = c
    b = bytearray(prefix)
    b[2 * 10188 + 1] = b[2 * 10211 + 1] = 0
    b[2 * t + 1] = 1
    b[2 * (t + k) + 1] = 2
    for i in range(j, j + d):
        b[2 * i] &= 127
    return b


def test(c):
    r = next(rows(run(skip(c) + encode("p"), False)))
    if r[7] and r[11] == 10 and r[14] >= 8:
        n, hp, life, m = score(r)
        return -int(m >= 400), hp, n, -r[14], life, r[17] // 512, c


if __name__ == "__main__":
    cases = list(
        product(
            range(10185, 10194, 2),
            range(13, 25, 2),
            range(10184, 10216, 2),
            [0, 2, 4, 6],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(z[0] < 0 for z in out), out[:1])
    Path(".local/leftskip").write_text(repr(out))
    if out:
        Path("leftskip.txt").write_text(compact(skip(out[0][-1])))
