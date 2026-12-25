import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import encode, rows, run
from select_run import compact

a = encode(Path("entrymatch.txt").read_text())
b = a[:15908] + a[15910:]


def check(seed):
    return seed, *[next(rows(run(s, False, seed=seed)))[:8] for s in (a, b)]


if __name__ == "__main__":
    assert next(rows(run(b, False)))[:3] == [11686, 91, 7093]
    Path("earlydoor.txt").write_text(compact(b))
    with ThreadPoolExecutor(6) as pool:
        out = list(pool.map(check, range(151001, 151129)))
    print(Counter((s[1], t[1]) for _, s, t in out))
    Path("earlydoor-check.json").write_text(json.dumps(out) + "\n")
