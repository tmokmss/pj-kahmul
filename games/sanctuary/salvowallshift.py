import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from salvoapproach import approach
from salvocoastline import move, rows, run

starts = {}
for x, q, r in json.loads(Path("salvocoastline.json").read_text()):
    if x < 1061000 and r[6] == -1248:
        starts.setdefault(x, q)


def shift(q):
    x, lift, turn, first = q
    return move(starts[x]) + approach((7404, lift, turn, first))[2 * 7405 :]


def test(q):
    v = shift(q)
    r = next(rows(run(v, False)))
    m = re.search(r"\|322,1648,56,(\d+),(\d+)", r[-1])
    if not m or int(m[1]) > 968:
        return
    a = list(rows(run(v).split("@ 7430 ", 1)[1]))
    tick = next((p[2] for p in a if re.search(r"\|322,1648,56,\d+,2\b", p[-1])), None)
    return [tick or 9999, q, a[q[-1] - 7430][:15], r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(starts, range(7423, 7428), range(7439, 7446), range(7439, 7443))
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(starts), len(jobs), len(out), sum(t[0] != 9999 for t in out), out[:1])
    Path("salvowallshift.json").write_text(json.dumps(out) + "\n")
