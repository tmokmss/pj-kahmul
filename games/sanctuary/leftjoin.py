from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from leftorbit import base
from run import encode, rows, run
from select_run import compact

prefix = encode(Path("leftsave6.txt").read_text())


def join(c):
    t, k, d = c
    b = (
        prefix
        + encode(f".{t - 10338} r{k} .{10732 + d - t - k}")
        + base[21580:22254]
        + encode("f70 .230")
    )
    return b


def test(c):
    b = join(c)
    r = next(rows(run(b, False)))
    if r[1] == 91 or r[2] >= 6580:
        return -r[1], r[15], r[2], r[7], c


if __name__ == "__main__":
    cases = list(product(range(10405, 10565, 10), range(99, 122), range(-3, 4)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(z[0] == -91 for z in out), out[:1])
    Path(".local/leftjoin").write_text(repr(out))
    if out:
        b = join(out[0][-1])
        end = next((r[0] for r in rows(run(b)) if r[1] == 91), len(b) // 2)
        Path("leftjoin.txt").write_text(compact(b[: 2 * end]))
