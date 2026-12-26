import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run

base = encode(Path("mesahoverfast.txt").read_text())


def approach(q):
    jump, lift, turn, first = q
    v = bytearray(base[: 2 * 7707])
    for k in range(7404, 7455):
        b = 64 * (k >= jump and k not in (lift - 1, turn))
        f = 128 * (k < lift or k in (first, first + 4))
        d = 4 * (lift <= k < turn and not f)
        v[2 * k : 2 * k + 2] = bytes(
            (1 | b | f | d, b | f | 2 * (k == first - 1) | (k == first + 5))
        )
    return bytes(v)


def test(q):
    v = approach(q)
    r = next(rows(run(v, False)))
    m = re.search(r"\|322,1648,56,(\d+),(\d+)", r[-1])
    if not m or int(m[1]) == 1000:
        return
    tick = 9999
    if m[2] == "2":
        tick = next(
            s[2]
            for s in rows(run(v).split("@ 7680 ", 1)[1])
            if re.search(r"\|322,1648,56,\d+,2\b", s[-1])
        )
    return [tick, int(m[1]), q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert approach((7404, 7425, 7442, 7442)) == base[: 2 * 7707]
    jobs = list(
        product(
            range(7404, 7409), range(7421, 7431), range(7435, 7446), range(7438, 7444)
        )
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] < 9999 for t in out), out[:1])
    Path("salvoapproach.json").write_text(json.dumps(out) + "\n")
