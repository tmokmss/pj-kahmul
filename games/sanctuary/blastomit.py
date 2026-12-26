import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastgrade import landing, test, volley
from run import encode, rows, run

if __name__ == "__main__":
    data = json.loads(Path("blastdrift-search.json").read_text())
    prior = json.loads(Path("blastgrade-search.json").read_text())[0]
    seen = {tuple(q) for _, _, q, _ in prior}
    missed = [r for r in data if tuple(r[1]) not in seen]
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        landed = sorted(pool.map(landing, missed))
        jobs = [
            (q, r[0], d, b)
            for _, _, q, r in landed
            for d, b in product([7, 8, 9, 10], [3, 10, 14, 15, 16])
        ]
        out = sorted(filter(None, pool.map(test, jobs)))
        hits = []
        for _, c, _ in out:
            a = rows(run(volley(c) + encode("rp rsb r rsb r")).split("@ 8000 ", 1)[1])
            t = next(
                (
                    p[2]
                    for p in a
                    if any(
                        n.startswith("322,1584,200,") and n.strip().endswith(",2")
                        for n in p[-1].split("|")
                    )
                ),
                None,
            )
            hits.append([t, c])
    print(len(landed), len(jobs), len(out), hits[:2])
    Path("blastomit-search.json").write_text(json.dumps([landed, out, hits]) + "\n")
