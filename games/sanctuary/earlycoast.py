import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from firstcoast import test

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (7209, t, h, l, 43 - h - d)
        for t, h, d in product(range(7211, 7231), range(14, 33), [0, 10])
        for l in (h, h - 6)
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("earlycoast-search.json").write_text(json.dumps(out) + "\n")
