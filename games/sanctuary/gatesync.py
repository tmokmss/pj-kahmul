import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gateland import join
from run import rows, run


def sync(z, q):
    t, j, x, u, c = z
    return join((t, j, x + 798 * q, u, c))


def test(pair):
    z, q = pair
    d = 3500 - z[0]
    v = sync(z, q)
    r = next(rows(run(v[: 2 * (3600 - d)], False)))
    if not re.search(r"322,1792,136,\d+,2", r[-1]):
        return
    a = next(rows(run(v[: 2 * (3847 - d)], False)))
    if not re.search(r"322,1584,200,\d+,2", a[-1]):
        return
    e = next(rows(run(v, False)))
    return -e[1], e[2], a[7], r[3], z, q


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = json.loads(Path(".local/gateland").read_text())
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, product(cases, range(-3, 4)))))
    print(len(cases) * 7, len(out), out[:2])
    Path(".local/gatesync").write_text(json.dumps(out))
