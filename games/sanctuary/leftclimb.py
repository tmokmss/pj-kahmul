import random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import encode, rows, run
from select_run import compact

prefix = encode(Path("leftsix.txt").read_text())


def climb(c):
    t, k, j, s, h = c
    b = prefix + encode(
        f".{t - 10338} lf{k} uf{j - t - k} jf{s} luf3 ujf{h} rjf20 rf24 f160"
    )
    return b[: 2 * 11126]


def test(c):
    b = climb(c)
    r = next(rows(run(b, False)))
    if r[7]:
        return r[15], abs(r[3] // 512 - 268) + abs(r[4] // 512 - 127), r[7], r[16], c


if __name__ == "__main__":
    g = random.Random(7728)
    cases = [
        (
            g.randint(10410, 10620),
            g.randint(87, 125),
            g.randint(10864, 10910),
            g.randint(14, 29),
            g.randint(9, 28),
        )
        for _ in range(2400)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[3] for z in out), out[:1])
    Path(".local/leftclimb").write_text(repr(out))
    if out:
        Path("leftclimb.txt").write_text(compact(climb(out[0][-1])))
