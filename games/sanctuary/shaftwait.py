import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode
from shaftrejoincheck import fast, keyboard, rows, run


def wait(q):
    move, n, boost = q
    v = (
        fast[:1552]
        + encode(move) * n
        + fast[1552:1558]
        + encode("rjo") * boost
        + fast[1566:]
    )
    assert keyboard(v) == v
    return v


def test(job):
    q, s = job
    v = wait(q)
    a = list(rows(run(v[: 2 * (826 + q[1] + q[2] - 4)], seed=s).split("@ 772 ", 1)[1]))
    return [q, s, a[3][13], a[-1][:15]]


if __name__ == "__main__":
    qs = list(product([".", "l", "r"], [2, 4, 7, 10, 14, 20, 28], [3, 4, 5]))
    jobs = list(product(qs, range(310001, 310025)))
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, jobs))
    summary = []
    for q in qs:
        a = [r for p, s, x, r in out if p == q and x < 15]
        summary.append(
            [
                -sum(r[12:14] == [2, 1] and r[4] >= 490 * 512 for r in a),
                -sum(r[12:14] == [2, 1] for r in a),
                q,
                a[0][3:9],
            ]
        )
    print(len(out), len(a), sorted(summary)[:3])
    Path("shaftwait-search.json").write_text(json.dumps(sorted(summary)) + "\n")
