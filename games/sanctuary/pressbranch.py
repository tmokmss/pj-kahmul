import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from pressadapt import compare

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(compare, range(278001, 278065)))
    selected = {}
    for r in data:
        if len(r) > 4:
            selected[r[0]] = 4 if 11 <= r[3][7] <= 22 else 5
    for i in (4, 5, None):
        outcomes = [r[i or selected[r[0]]] for r in data if r[0] in selected]
        print(
            len(outcomes),
            Counter(x[0][2] for x in outcomes),
            sum(bool(x[0][4]) for x in outcomes),
            Counter(x[-1][1] for x in outcomes),
        )
    Path("pressbranch.json").write_text(json.dumps([selected, data]) + "\n")
