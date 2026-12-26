import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from breachjump import base
from run import rows, run


def clear(q):
    stop, phase, i, j = q
    v = bytearray(base)
    for k in range(9937, 10000):
        fire = 128 * (k in (i, j) or (k < stop and k % 2 == phase))
        v[2 * k] = (v[2 * k] & 127) | fire
        v[2 * k + 1] = (v[2 * k + 1] & 124) | fire | (k == stop)
    return bytes(v)


def test(q):
    v = clear(q)
    e = next(rows(run(v[: 2 * 10346], False)))
    hp = [int(re.search(rf"\|322,{x},184,(\d+),", e[-1])[1]) for x in (368, 336)]
    if max(hp) > 968:
        return [max(hp), q, hp]
    a = list(rows(run(v[: 2 * 10347]).split("@ 9976 ", 1)[1]))
    hits = [
        next(r[2] for r in a if re.search(rf"\|322,{x},184,\d+,2\b", r[-1]))
        for x in (368, 336)
    ]
    return [max(hp), q, hp, hits, next(rows(run(v, False)))[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert clear((9937, 0, 9971, 9990)) == base
    jobs = [
        (stop, p, i, i + d)
        for stop, p, i, d in product(
            [9944, 9949, 9954, 9959, 9964], range(2), range(9952, 9972), range(8, 25)
        )
        if i > stop + 1
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(len(t) > 3 for t in out), out[:2])
    Path("arcclear.json").write_text(json.dumps(out) + "\n")
