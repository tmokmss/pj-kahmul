from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from select_run import compact
from snackbomb import bomb

prefix = bomb(literal_eval(Path(".local/snackbomb").read_text())[0][-1])


def leave(c):
    start, end, jump, d = c
    b = bytearray(prefix)
    for i in range(6066, 6135):
        b[2 * i] = (
            (b[2 * i] & 128)
            | (2 if start <= i < end else 1)
            | (64 if jump <= i < jump + d else 0)
        )
    return b


def test(c):
    b = leave(c)
    r = next(rows(run(b[: 2 * 6355], False)))
    if r[7] >= 35 and r[16] >= 101:
        e = next(rows(run(b, False)))
        return -e[1], e[2], -r[7], r[15], c


if __name__ == "__main__":
    cases = list(
        product(
            range(6070, 6084, 2),
            range(6089, 6106, 2),
            range(6112, 6128, 2),
            [3, 4, 5, 6],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:1])
    Path(".local/snackexit").write_text(repr(out))
    if out:
        b = leave(out[0][-1])
        end = next((r[0] for r in rows(run(b)) if r[1] == 91), 6355)
        Path("snackexit.txt").write_text(compact(b[: 2 * end]))
