import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from buteretreat import encode, keyboard, rows, run, setup


def hop(q):
    (s, b, wait, r), start, delay = q
    extra = keyboard(
        encode(f"f{wait - 36} rf{36 - start} rjf{start} jf{delay} l ljf{83 - delay}")
    )
    a = list(rows(run(b + extra, seed=s)))
    t = next((t[:10] for t in a if t[2] == r[2] + wait), None)
    return [s, start, delay, t, a[-1][:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(2) as pool:
        found = list(
            filter(
                None, pool.map(setup, json.loads(Path("buteadapt.json").read_text()))
            )
        )
        jobs = list(product(found, range(8, 24, 2), [1, 4, 8, 12]))
        out = list(pool.map(hop, jobs))
    ok = [x for x in out if x[4][7] > 0 and x[4][3] < 640 * 512]
    print(len(out), len(ok), {x[0] for x in ok})
    Path("butehop-search.json").write_text(json.dumps(out) + "\n")
