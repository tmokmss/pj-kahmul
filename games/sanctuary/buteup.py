import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from buteretreat import encode, keyboard, rows, run, setup


def jump(q):
    (s, b, wait, r), lead, turn = q
    extra = keyboard(encode(f"f{wait - lead} jf4 . ujf{lead + turn - 5} l lfjo60"))
    v = b + extra
    assert keyboard(v) == v
    a = list(rows(run(v, seed=s)))
    boom = next((t[:10] for t in a if t[2] == r[2] + wait), None)
    return [
        s,
        lead,
        turn,
        wait,
        r,
        boom,
        a[-1][:15],
        min(t[3] for t in a if t[0] >= r[0]),
    ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(2) as pool:
        found = list(
            filter(
                None, pool.map(setup, json.loads(Path("buteadapt.json").read_text()))
            )
        )
        jobs = list(product(found, range(12, 34, 2), [1, 4, 8, 12]))
        out = list(pool.map(jump, jobs))
    ok = [x for x in out if x[6][7] > 0 and x[7] < 640 * 512]
    print(len(found), len(out), len(ok), {x[0] for x in ok}, ok[:1])
    Path("buteup-search.json").write_text(json.dumps(out) + "\n")
