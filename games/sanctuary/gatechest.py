import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gatearch import arch
from phaseproof import new
from run import rows, run


def chest(c):
    p, n, j, k, d = c
    v = arch((p, n, j, k))
    delta = 3500 - p[0][0]
    return v[: 2 * (4780 - delta)] + bytes([65, 0]) * d + new[9560:]


def test(c):
    v = chest(c)
    d = 3500 - c[0][0][0] - c[-1]
    a = next(rows(run(v[: 2 * (4910 - d)], False)))
    if re.search(r"322,672,\d+,\d+,2", a[-1]):
        e = next(rows(run(v, False)))
        return -e[1], e[2], a[7], a[3], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    p = json.loads(Path(".local/gatepath").read_text())[0][1]
    cases = list(
        product(
            [p], [0, 2, 6, 12, 24, 40], range(4760, 4774), range(1, 5), range(5, 15)
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/gatechest").write_text(json.dumps(out))
