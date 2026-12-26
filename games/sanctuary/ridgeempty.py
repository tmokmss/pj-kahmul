import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from ridgecrossing import base, best, crossing, enter, keyboard, rows, run
from run import encode


def adapt(r, q):
    jump, hold, coast, boost = q
    v = enter(base, r)
    n = 4 * (r[8] < 14)
    at = 2 * (7185 - 6589 + n)
    z = v[:at] + best[2 * 7185 : 2 * 7246] + v[at + 120 :]
    if r[8] >= 14:
        return z
    p = (
        encode("l") * (jump - 34)
        + encode("ljo") * hold
        + encode("l") * coast
        + encode("ljo") * boost
    )
    return z[:68] + p + z[92:]


def test(q):
    z = keys + adapt(d[2], q)[:1900]
    assert keyboard(z) == z
    a = list(rows(run(z, seed=d[0]).split(f"@ {d[2][0]} ", 1)[1]))
    hit = next(
        (r[2] - d[2][2] for r in a if re.search(r"\|322,1648,56,\d+,2\b", r[-1])), 9999
    )
    return [hit, q, a[-1][:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    d, keys = crossing((314001, 0, 11))
    jobs = list(product(range(36, 41), range(1, 6), range(1, 6), range(2, 13)))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] < 9999 for r in out), out[:1])
    Path("ridgeempty-search.json").write_text(json.dumps(out) + "\n")
