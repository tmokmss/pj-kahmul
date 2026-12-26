import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurtrush import rows, run, rush


def pair(q):
    i, n, x, y = q
    v = bytearray(rush((i, n)))
    d = i - 9393 - n
    for k in (9971, 9990, x, y):
        v[2 * (k + d)] ^= 128
        v[2 * (k + d) + 1] ^= 128
    return bytes(v)


def test(q):
    v = pair(q)
    r = next(rows(run(v[: 2 * 10600], False)))
    if not all(re.search(rf"\|322,{x},184,\d+,2\b", r[-1]) for x in (368, 336)):
        return
    a = list(rows(run(v).split("@ 10200 ", 1)[1]))
    t = next(
        r[2]
        for r in a
        if all(re.search(rf"\|322,{x},184,\d+,2\b", r[-1]) for x in (368, 336))
    )
    p = next((r for r in a if r[1] != 82), None)
    return [p[2] if p else 9999, t, q, p[:15] if p else None, a[-1][:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            range(9602, 9605), range(6), range(9967, 9977), range(9986, 9997)
        )
        if 0 <= q[0] - 9602 + 3 - q[1] <= 3
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] != 9999 for t in out), out[:1])
    Path("mesahurtpair.json").write_text(json.dumps(out) + "\n")
