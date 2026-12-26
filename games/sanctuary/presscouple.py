import json
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path

from presscycle import change, compact, test

if __name__ == "__main__":
    a = json.loads(Path("presscycle-search.json").read_text())
    actions = [
        r[2][0] for r in a if r[1] < 30 and r[2][0][1] != 128 and r[2][0][1] != 132
    ]
    jobs = [(p, q) for p, q in combinations(actions, 2) if p[0] != q[0]]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("presscouple-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("presscouple.txt").write_text(compact(change(out[0][2])))
