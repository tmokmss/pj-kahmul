import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownalignseed import best
from run import rows, run


def dive(q):
    start, dir1, hold, second, phase = q
    v = bytearray(best)
    for i in range(9291, 9344):
        jump = start <= i < start + hold or i >= second
        f = 128 * (i % 2 == phase)
        d = dir1 if i == start else 1
        v[2 * i] = d | 64 * jump | f
        v[2 * i + 1] = 64 * jump | f
    return bytes(v)


def test(q):
    r = next(rows(run(dive(q)[: 2 * 9343], False)))
    if r[7] < 37:
        return
    return [r[3] + max(0, r[4] - 193 * 512), q, r[:15]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(9291, 9305, 2), [8, 1], [1, 3, 6, 10], range(9315, 9336, 2), [0, 1]
        )
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        sum(t[2][3] <= 1120 * 512 and t[2][4] <= 193 * 512 for t in out),
        out[:1],
    )
    Path("mesadive.json").write_text(json.dumps(out) + "\n")
