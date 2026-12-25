import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from select_run import compact
from speedempty import inputs
from speedlimits import rows, run


def move(c):
    k, t, n, d = c
    w = inputs((k, 12, 10627, 10665))
    for j in range(t, t + n):
        w[2 * j] = w[2 * j] & 252 | d
    return w


def test(c):
    r = next(rows(run(move(c)[:21260], False)))
    return abs(r[3] - 186460) + abs(r[4] - 65506) + abs(r[5]), c


if __name__ == "__main__":
    cases = [
        (k, t, n, d)
        for k, t, n, d in product(
            [11, 12, 13], range(10566, 10622, 2), [1, 2, 4, 6, 8], [0, 1, 2]
        )
        if t + n <= 10626 and d != int(t >= 10565 + k)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), out[:4], flush=True)
    Path(".local/speedalign").write_text(json.dumps(out))

    def trial(z):
        c, s, b = z
        w = move(c)
        for j in range(10572, 10626):
            fire = 128 if (j - 10572) % 2 == 0 and j < 10572 + 2 * s else 0
            w[2 * j] = (w[2 * j] & 127) | fire
            w[2 * j + 1] = (w[2 * j + 1] & 127) | fire
        w[2 * 10627 + 1] &= 252
        w[2 * b + 1] |= 1
        return w

    def score(z):
        r = next(rows(run(trial(z), False)))
        return -r[1], r[2], r[15], z

    with ThreadPoolExecutor(6) as pool:
        results = sorted(
            pool.map(
                score,
                product([c for _, c in out[:12]], range(27), [10625, 10627, 10629]),
            )
        )
    print(len(results), sum(x[0] == -91 for x in results), results[:2])
    Path("speedalign.json").write_text(
        json.dumps([len(out), out[:12], len(results), results[:4]]) + "\n"
    )
    if results[0][0] == -91 and results[0][1] <= 6394:
        w = trial(results[0][-1])
        n = next(r[0] for r in rows(run(w)) if r[1] == 91)
        Path("speedalign.txt").write_text(compact(w[: 2 * n]))
