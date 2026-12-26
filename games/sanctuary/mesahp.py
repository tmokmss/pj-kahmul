import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from mesaholdcheck import test

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(test, range(306001, 306193)))
    for high in (False, True):
        ok = [r for r in data if len(r) == 7 and (r[3][7] >= 21) == high]
        print(
            high,
            len(ok),
            [
                [sum(r[i][j] is not None for r in ok) for j in range(3)]
                for i in [4, 5, 6]
            ],
        )
    Path("mesahp.json").write_text(json.dumps(data) + "\n")
