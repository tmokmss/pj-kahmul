import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from volleyspread import test

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(
            range(11681, 11687), range(13, 20), [11671], range(1, 16), [0, 128, 132]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] < 2973 for r in out), out[:1])
    Path("volleylate.json").write_text(json.dumps(out) + "\n")
