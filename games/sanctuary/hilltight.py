from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from hillrelease import finish, join, test
from run import rows, run
from select_run import compact

if __name__ == "__main__":
    cases = [
        (t, j, k, h, p, 0)
        for t, j, k, h, p in product(
            [2815, 2816], range(6, 12), range(1, 6), range(36, 49), range(1, 11)
        )
        if 2866 <= t + j + k + h + p <= 2876
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
        wins = sorted(filter(None, pool.map(finish, [z for z in out if z[0] <= 1895])))
    print(len(cases), len(out), Counter(z[0] for z in out), len(wins), wins[:1])
    Path(".local/hilltight").write_text(repr(wins))
    if wins:
        b = join(wins[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("hilltight.txt").write_text(compact(b[: 2 * t]))
