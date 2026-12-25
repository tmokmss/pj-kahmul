from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from leftmirror import mirror
from run import encode, rows, run
from select_run import compact

prefix = encode(Path("leftskip.txt").read_text())


def eight(c):
    k, d, t, s, swap = c
    b = mirror((10405, k, d))
    b[: len(prefix)] = prefix
    if swap:
        b[20681] = 2
        b[21101] = 1
    for i in range(t, 11065):
        off = i - t
        b[2 * i] = (1 if off < s else 2 if off == s else 0) | (
            128 if not off % 2 else 0
        )
        b[2 * i + 1] = int(off == 0) + 2 * int(off == 32)
    return b


def test(c):
    r = next(rows(run(eight(c), False)))
    return -r[1], r[15], r[2], r[7], c


if __name__ == "__main__":
    cases = list(
        product(
            range(107, 114),
            range(-8, 5, 2),
            range(10983, 10999, 2),
            [1, 3, 5],
            range(2),
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(cases), sum(z[0] == -91 for z in out), out[:1])
    Path(".local/lefteight").write_text(repr(out))
    b = eight(out[0][-1])
    end = next((r[0] for r in rows(run(b)) if r[1] == 91), len(b) // 2)
    Path("lefteight.txt").write_text(compact(b[: 2 * end]))
