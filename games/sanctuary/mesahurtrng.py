import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurtshot import base, rows, run, test

if __name__ == "__main__":
    valid = [
        r[0]
        for r in rows(run(base))
        if 7440 <= r[0] < 8680
        and r[22] == 3
        and r[-1].startswith("Ended")
        and not base[2 * r[0]] & 32
    ]
    jobs = [
        q for q in product(valid, [0, 128, 132, 136]) if base[2 * q[0]] & 140 != q[1]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -3 for t in out), out[:2])
    Path("mesahurtrng.json").write_text(json.dumps(out) + "\n")
