import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from driftearly import boost, compact, early, new

if __name__ == "__main__":
    cases = [
        c
        for c in product(range(388, 394), range(21, 31), range(415, 426), range(6, 16))
        if c[0] + c[1] < c[2]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(early, cases)))
    print(len(cases), len(out), Counter(z[1] for z in out if z[0] == -91), out[:1])
    Path(".local/driftlate").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        _, _, t, c = out[0]
        Path("driftlate.txt").write_text(compact(boost(c)[: 2 * (215 + t)] + new[942:]))
