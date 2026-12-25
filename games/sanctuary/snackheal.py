from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import rows, run
from select_run import compact
from snackjoin import base, join


def heal(c):
    z, n = c
    t = 4952 + z[0] - 2825
    b = bytearray(join(z))
    item = b[2 * t + 2 : 2 * (t + 217)]
    del b[2 * t + 2 : 2 * (t + 217)]
    b[2 * t] = 1
    b[2 * (t - n)] |= 32
    b[2 * (t - n + 1) : 2 * (t - n + 1)] = item
    return b


def test(c):
    r = next(rows(run(heal(c), False)))
    return r[1], r[2], r[7], c


if __name__ == "__main__":
    options = literal_eval(Path(".local/snackturn").read_text())
    cases = [
        (z, n)
        for z in options[:60]
        for n in range(284, 389, 5)
        if not base[2 * (4952 - n)] & 64
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    wins = [z for z in out if z[0] == 91]
    print(
        len(cases),
        Counter(z[0] for z in out),
        Counter(z[1] // 500 for z in out),
        wins[:1],
    )
    Path(".local/snackheal").write_text(repr(out))
    if wins:
        Path("snackheal.txt").write_text(compact(heal(wins[0][-1])))
