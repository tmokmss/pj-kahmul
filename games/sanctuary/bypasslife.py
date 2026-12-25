import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run

base = encode(Path("shelfarm.txt").read_text())


def bypass(c):
    t, j, h = c
    return (
        base[:2118]
        + encode("rp")
        + encode("s") * (t - 1060)
        + encode("rs") * (j - t)
        + encode("rjs") * h
        + encode("rf130")
    )


def test(c):
    r = next(rows(run(bypass(c)[:2580], False)))
    if "901," in r[-1][:24] and r[1] == 80:
        return r[2], r[3], r[4], r[5], r[6], r[8], c


if __name__ == "__main__":
    cases = list(product(range(1060, 1113, 2), range(1115, 1156), [12, 48, 50]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:1], Counter(z[0] for z in out).most_common(5))
    Path(".local/bypasslife").write_text(json.dumps(out))
