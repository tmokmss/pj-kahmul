import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gaprise import b0
from run import rows, run


def jump(c):
    i, j, k, d = c
    b = bytearray(b0[: 2 * k])
    for t in range(9759, k):
        b[2 * t] = (
            (b[2 * t] & 128)
            | (2 if t <= i + j else d)
            | (64 if t == 9765 or i <= t < i + j else 0)
        )
        b[2 * t + 1] = (b[2 * t + 1] & 128) | (b[2 * t] & 64)
    return b + b0[2 * 9775 :]


def test(c):
    b = jump(c)
    p = next(rows(run(b[: 2 * (9874 + c[2] - 9775)], False)))
    if p[4] == 8192 and p[7] == 39 and "Msg(390," in p[-1]:
        q = next(rows(run(b, False)))
        return [-q[1], q[2], c, p[:15], q[:15]]


if __name__ == "__main__":
    jobs = [
        (i, j, k, d)
        for i, j, k, d in product(
            range(9767, 9775), range(1, 10), range(9770, 9788), [5, 4, 6]
        )
        if i + j < k
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("gapjump-search.json").write_text(json.dumps(out) + "\n")
