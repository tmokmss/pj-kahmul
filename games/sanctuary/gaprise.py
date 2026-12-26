import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gapalign import align
from run import rows, run

b0 = align((216, 0, 9432))


def rise(c):
    i, j, k = c
    b = bytearray(b0)
    for t in range(9759, 9775):
        b[2 * t] = (b[2 * t] & 128) | (2 if t <= j else 5) | (64 if i <= t <= j else 0)
        b[2 * t + 1] = (b[2 * t + 1] & 128) | (64 if i <= t <= j else 0)
    return b[: 2 * k] + b0[2 * 9775 :]


def test(c):
    b = rise(c)
    p = next(rows(run(b[: 2 * (9874 + c[2] - 9775)], False)))
    if p[4] == 8192 and p[7] == 39 and "Msg(390," in p[-1]:
        q = next(rows(run(b, False)))
        return [-q[1], q[2], c, p[:15], q[:15]]


if __name__ == "__main__":
    jobs = [
        (i, j, k)
        for i, j, k in product(range(9759, 9765), range(9760, 9770), range(9765, 9776))
        if i <= j < k - 1
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("gaprise-search.json").write_text(json.dumps(out) + "\n")
