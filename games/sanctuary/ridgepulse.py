import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from ridgedrop import fall
from run import rows, run
from select_run import compact


def test(q):
    z = fall(q)
    r = next(rows(run(z[: 2 * (q[2] + q[3] + 155)], False)))
    if r[7] == 50 and r[4] >= 174000 and r[3] >= 34000:
        result = next(rows(run(z, False)))
        return [-result[1], result[2], q, r[:15], result[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(216, 224), range(218, 228), range(239, 248), range(1, 6))
        if q[0] + 2 <= q[1] and q[2] + q[3] < 252
    ]
    with ThreadPoolExecutor(2) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("ridgepulse-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 5877:
        Path("ridgepulse.txt").write_text(compact(fall(out[0][2])))
