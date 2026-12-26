import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from shaftrejoincheck import join, rows, run, selected


def test(job):
    q, seed = job
    z = join(q)
    r = next(rows(run(z[: 2 * (829 - q[-1])], False, seed=seed)))
    return [q, seed, r[:15]]


if __name__ == "__main__":
    qs = [selected] + [
        (4, i, j, k, 3)
        for i, j, k in product(range(791, 799), [795, 796, 797], range(800, 804))
        if (i, j, k) != (793, 796, 800)
    ]
    jobs = list(product(qs, range(310001, 310025)))
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, jobs))
    summary = []
    for q in qs:
        a = [r for p, s, r in out if p == q]
        summary.append(
            [
                -sum(r[12:14] == [2, 1] and r[4] >= 490 * 512 for r in a),
                -sum(r[12:14] == [2, 1] for r in a),
                q,
                a[0][3:9],
            ]
        )
    print(len(out), summary[:1], sorted(summary)[:3])
    Path("shaftxp-search.json").write_text(json.dumps(sorted(summary)) + "\n")
