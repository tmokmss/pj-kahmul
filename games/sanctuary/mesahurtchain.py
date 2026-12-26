import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownalignseed import best
from mesahurtjump import jump
from run import rows, run

base = jump((9569, 1, 9586, 5)) + best[2 * 9393 :]


def chain(q):
    begin, n, b, first, gap = q
    v = bytearray(base)
    for i in range(9610, 9655):
        k = 64 * (begin <= i < begin + n or i >= begin + b)
        f = 128 * (
            i in (first, first + gap)
            or (i < first - 2 and i >= begin + 4 and (i - begin) % 2 == 0)
        )
        v[2 * i] = 1 | k | f
        v[2 * i + 1] = k | f | 2 * (i == begin + 3) | (i == first - 2)
    return bytes(v)


def test(q):
    v = chain(q)
    r = next(rows(run(v[: 2 * 9690], False)))
    m = re.search(r"\|322,672,200,(\d+),(\d+)", r[-1])
    if not m or int(m[1]) == 1000:
        return
    tick = 9999
    if int(m[2]) == 2:
        tick = next(
            s[2]
            for s in rows(run(v[: 2 * 9690]).split("@ 9650 ", 1)[1])
            if re.search(r"\|322,672,200,\d+,2\b", s[-1])
        )
    return [tick, int(m[1]), q, r[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            [9610, 9612, 9614, 9615],
            range(6, 12),
            range(10, 17),
            range(9627, 9638),
            [4, 5],
        )
        if q[1] < q[2] and q[0] + q[2] <= q[3]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] < 9999 for t in out), out[:1])
    Path("mesahurtchain.json").write_text(json.dumps(out) + "\n")
