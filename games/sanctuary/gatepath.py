import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from gatesync import sync
from run import rows, run


def path(pair):
    z, q = pair
    d = 3500 - z[0]
    a = list(rows(run(sync(z, q)[: 2 * (5000 - d)])))
    if len(a) > 4860 - d:
        return [
            a[i - d][2:15]
            for i in (3940, 4000, 4085, 4600, 4700, 4750, 4860, 4950)
            if len(a) > i - d
        ], pair


if __name__ == "__main__":
    cases = [r[-2:] for r in json.loads(Path(".local/gatesync").read_text())]
    with ThreadPoolExecutor(6) as pool:
        out = list(filter(None, pool.map(path, cases)))
    print(len(cases), len(out))
    for i in range(7):
        print(i, len({tuple(r[i][1:]) for r, c in out}), min(r[i][1] for r, c in out))
    Path(".local/gatepath").write_text(json.dumps(out))
