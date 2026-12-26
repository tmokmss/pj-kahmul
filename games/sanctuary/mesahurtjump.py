import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurtbrake import base
from run import rows, run


def jump(q):
    i, n, j, m = q
    v = bytearray(base)
    for k in range(9567, 9614):
        if i <= k < i + n or j <= k < j + m:
            v[2 * k] |= 64
            v[2 * k + 1] |= 64
    return bytes(v)


def test(q):
    r = next(rows(run(jump(q), False)))
    if r[11] != 10 or r[2] != 2582 or "322,864,184,966,2" not in r[-1]:
        return
    return [-r[12], -r[13], q, r[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            range(9567, 9589), [1, 3, 6], range(9571, 9602, 3), [1, 5, 12, 19]
        )
        if q[0] + q[1] < q[2]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -3 for t in out), out[:1])
    Path("mesahurtjump.json").write_text(json.dumps(out) + "\n")
