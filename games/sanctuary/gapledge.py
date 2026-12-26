import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gapchest import chest
from run import rows, run
from select_run import compact

starts = {}
for _, _, c, d, p, _ in json.loads(Path("gapchest-search.json").read_text()):
    if 3194 <= p[2] <= 3198 and p[7] == 39:
        starts.setdefault(tuple(p[2:7]), (c, d))
opts = list(starts.values())


def fall(c):
    k, l, r, t = c
    m, d = opts[k]
    b = bytearray(chest(m))
    for h in range(9984, 10035):
        i = 2 * (h + d)
        b[i] = b[i] & 252 | (2 if l <= h < r else 1)
        if t <= h < t + 6:
            b[i] &= 127
            b[i + 1] &= 127
    return b, d


def test(c):
    b, d = fall(c)
    r = next(rows(run(b[: 2 * (10030 + d)], False)))
    if r[7] != 34 or r[4] != 8192 or abs(r[3] - 504 * 512) > 2400:
        return
    q = next(rows(run(b, False)))
    return [-q[1], q[2], c, r[:15], q[:17]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(len(opts)),
            range(9994, 10005, 2),
            range(10008, 10021, 2),
            [9996, 10002, 10006],
        )
    )
    print(len(opts), len(jobs), flush=True)
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("gapledge-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("gapledge.txt").write_text(compact(fall(out[0][2])[0]))
