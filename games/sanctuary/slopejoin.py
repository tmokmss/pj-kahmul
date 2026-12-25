import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from slopekick import b, kick, rows, run


def test(pair):
    c, d = pair
    v = kick(c) + b[5080 + 2 * d :]
    a = next(rows(run(v[: 6358 - 2 * d], False)))
    if a[1] == 82 and a[7] >= 40:
        return a[:11], next(rows(run(v, False)))[:8], c, d


if __name__ == "__main__":
    cases = [r[-1] for r in json.loads(Path(".local/slopekick").read_text())[:300]]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, product(cases, range(5)))))
    print(len(out), out[:2])
    Path(".local/slopejoin").write_text(json.dumps(out))
