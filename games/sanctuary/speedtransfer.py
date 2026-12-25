import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from dashbridge import link
from select_run import compact
from speedempty import inputs
from speedlimits import encode, keyboard, rows, run

best = encode(Path("speedempty.txt").read_text())
prefix = [encode(Path("dashbridge.txt").read_text()), link((1, 1, 0)), link((15, 8, 4))]
start = [next(r[0] for r in rows(run(w)) if r[16] == 420) - 73 for w in prefix]


def build(c):
    i, s, b, e = c
    return prefix[i][: 2 * start[i]] + inputs((13, s, b, e))[2 * 10557 :]


def test(c):
    r = next(rows(run(build(c), False)))
    return -r[1], r[2], r[15], c


if __name__ == "__main__":
    out = {}
    for i, j in [(10563, 10564), (10578, 10626), (10631, 10632), (10665, 10666)]:
        trials = []
        for delta in range(-2, 3):
            w = bytearray(best + bytes(360))
            mask = 3 if i > 10600 else 67 if i == 10563 else 1
            offset = int(i > 10600)
            for k in range(min(i, i + delta), max(j, j + delta)):
                p = 2 * k + offset
                value = (
                    (best[p - 2 * delta] & mask) if i + delta <= k < j + delta else 0
                )
                w[p] = (w[p] & ~mask) | value
                if i == 10563:
                    w[p + 1] = (w[p + 1] & 191) | (w[p] & 64)
            assert keyboard(w) == w
            if delta == 0:
                assert w[: len(best)] == best
            r = next(rows(run(w, False)))
            trials.append([delta, r[1], r[2], r[7], r[15]])
        out[i] = trials
    out["end"] = dict(
        Counter(next(rows(run(best, False, seed=s)))[1] for s in range(227101, 227165))
    )
    print(out, flush=True)
    cases = list(
        product(
            range(3),
            range(27),
            [10627, 10629, 10630, 10631],
            [10659, 10661, 10663, 10665, 10667],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        results = sorted(pool.map(test, cases))
    out["transfer"] = [
        len(results),
        sum(r[0] == -91 for r in results),
        [next(r for r in results if r[-1][0] == i) for i in range(3)],
    ]
    print(out["transfer"])
    Path("speedtransfer.json").write_text(json.dumps(out, indent=1) + "\n")
    if results[0][0] == -91 and results[0][1] < 6394:
        w = build(results[0][-1])
        n = next(r[0] for r in rows(run(w)) if r[1] == 91)
        Path("speedtransfer.txt").write_text(compact(w[: 2 * n]))
