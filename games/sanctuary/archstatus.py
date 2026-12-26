import json
import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from archsync import sync, winner
from run import rows, run


def detail(q):
    z = sync(q) if q else winner
    a = list(rows(run(z[: 2 * 10155]).split("@ 8900 ", 1)[1]))
    gates = [
        next((t[2] for t in a if re.search(rf"\|322,{x},{y},\d+,2\b", t[-1])), None)
        for x, y in ((864, 184), (672, 200), (368, 184), (336, 184))
    ]
    return [q, gates, [t[:15] for t in a if t[0] in [9110, 9248, 9720, 9790]]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [r[2] for r in json.loads(Path("archsync-search.json").read_text())]
    with ThreadPoolExecutor(3) as pool:
        out = list(pool.map(detail, jobs))
    print(detail(None)[1], Counter(tuple(r[1]) for r in out).most_common(12))
    Path("archstatus.json").write_text(json.dumps(out) + "\n")
