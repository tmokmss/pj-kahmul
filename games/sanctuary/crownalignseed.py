import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from crownstreamseed import compare
from crowntailseed import best as previous
from run import encode

best = encode(Path("crowntailfinish.txt").read_text())

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        out = list(
            pool.map(lambda s: compare(s, previous, best), range(339001, 339065))
        )
    print(
        len(out),
        sum(t[2][1] == 82 for t in out),
        sum(bool(t[3]) for t in out),
        sum(len(t) == 7 for t in out),
    )
    Path("crownalignseed.json").write_text(json.dumps(out) + "\n")
