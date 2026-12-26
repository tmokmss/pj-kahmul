import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ridgeadapt import trial

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(2) as pool:
        data = list(pool.map(trial, range(290001, 290065)))
    ok = [x for x in data if len(x) > 3]
    print(len(ok), sum(x[2][8] >= 14 for x in ok))
    for i in (3, 4, None):
        times = [x[i or (4 if x[2][8] >= 14 else 3)][0] for x in ok]
        print(
            [sum(t[k] is not None for t in times) for k in range(3)],
            sum(t[2] is not None and t[2] <= 547 for t in times),
            sum(t[2] == 543 for t in times),
        )
    Path("ridgefuel.json").write_text(json.dumps(data) + "\n")
