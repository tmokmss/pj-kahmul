import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from breachloot import best, test

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (i, d)
        for i, d in product(
            [*range(7850, 8390), *range(8501, 8578), *range(8870, 9070)],
            [0, 128, 132, 136],
        )
        if best[2 * i] & 140 != d
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("breachprior.json").write_text(json.dumps(out) + "\n")
