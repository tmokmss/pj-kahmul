import random
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import encode, rows, run
from select_run import compact


def perch(prefix, c):
    t, k, j, s, h, side, p = c
    return prefix + encode(
        f".{t - 10338} lf{k} uf{j - t - k} jf{s} luf3 ujf{h} rjf{side} rf{p} rsp f144"
    )


def test(c):
    b = perch(prefix, c)
    r = next(rows(run(b[:22252], False)))
    if r[7]:
        return r[15], -r[7], r[16], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    n = int(sys.argv[1])
    prefix = encode(Path(f"leftsave{n}.txt").read_text())
    g = random.Random(891)
    cases = [
        (
            g.randint(10420, 10620),
            g.randint(121, 172),
            g.randint(10872, 10915),
            g.randint(12, 29),
            g.randint(10, 31),
            g.randint(10, 28),
            g.randint(10, 36),
        )
        for _ in range(2200)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(f".local/leftperch{n}").write_text(repr(out))
    if out:
        Path(f"leftperch{n}.txt").write_text(compact(perch(prefix, out[0][-1])[:22252]))
