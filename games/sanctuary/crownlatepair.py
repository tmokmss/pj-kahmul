import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownalignseed import best
from run import rows, run


def latepair(q):
    boost, hold, fire, gap = q
    v = bytearray(best)
    for i in range(9311, 9359):
        f = 128 * (i in (fire, fire + gap) or (i < fire - 1 and i % 2 == 1))
        j = 64 * (boost <= i < boost + hold)
        v[2 * i] = 1 | j | f
        v[2 * i + 1] = j | f | (i == fire - 1)
    return bytes(v)


def test(q):
    v = latepair(q)
    r = next(rows(run(v[:18776], False)))
    m = re.search(r"\|322,864,184,(\d+),(\d+)", r[-1])
    if not m:
        return
    hp = int(m[1])
    if hp == 1000:
        return
    tick = (
        next(
            (
                s[2]
                for s in rows(run(v[:18776]).split("@ 9340 ", 1)[1])
                if re.search(r"\|322,864,184,\d+,2\b", s[-1])
            ),
            9999,
        )
        if hp <= 968
        else 9999
    )
    return [tick, hp, q, r[:15]]


if __name__ == "__main__":
    jobs = list(product(range(9317, 9325), [8, 12, 16, 18], range(9324, 9345), [4, 6]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("crownlatepair.json").write_text(json.dumps(out) + "\n")
