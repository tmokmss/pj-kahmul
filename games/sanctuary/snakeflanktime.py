import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from snakeflank import flank, rows, run


def timing(q):
    v = flank(q)
    a = list(rows(run(v).split("@ 7410 ", 1)[1]))
    p = next(r for r in a if re.search(r"\|322,1792,136,\d+,2\b", r[-1]))
    return [p[2], q, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        t[1] for t in json.loads(Path("snakeflank.json").read_text()) if t[3] == "2"
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(timing, jobs))
    print(len(out), out[:1])
    Path("snakeflanktime.json").write_text(json.dumps(out) + "\n")
