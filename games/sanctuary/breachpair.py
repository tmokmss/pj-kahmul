import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from breachjump import jump
from breachloot import best
from run import rows, run


def pair(q):
    return best[:18776] + jump(q)[18776:]


def test(q):
    v = pair(q)
    r = next(rows(run(v[: 2 * 9461], False)))
    if not re.search(r"\|322,672,200,\d+,2\b", r[-1]):
        return
    n = q[0]
    e = next(rows(run(v[: 2 * (10042 - n)], False)))
    return [
        -sum(bool(re.search(rf"\|322,{x},184,\d+,2\b", e[-1])) for x in (368, 336)),
        q,
        r[:15],
        e[:15],
    ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(
            [1, 2, 3], range(9399, 9406), range(9406, 9412), range(9412, 9420), [4, 5]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("breachpair.json").write_text(json.dumps(out) + "\n")
