import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from driftboost import boost
from driftcheck import new
from run import rows, run
from select_run import compact


def early(c):
    b = boost(c)
    a = next(rows(run(b[:924], False)))
    if a[2] <= 246 and a[8] == 50 and "900," in a[-1].split("|")[0]:
        d = 215 + a[2]
        v = b[: 2 * d] + new[942:]
        r = next(rows(run(v, False)))
        return -r[1], r[2], a[2], c


if __name__ == "__main__":
    cases = [
        c
        for c in product(range(387, 396), range(15, 25), range(406, 415), range(13, 21))
        if c[0] + c[1] < c[2]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(early, cases)))
    print(len(cases), len(out), Counter(z[1] for z in out if z[0] == -91), out[:1])
    Path(".local/driftearly").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        _, _, t, c = out[0]
        Path("driftearly.txt").write_text(
            compact(boost(c)[: 2 * (215 + t)] + new[942:])
        )
