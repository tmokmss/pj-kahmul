import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from buteadapt import encode, heal, keyboard, new, prefix, rows, run
from select_run import compact


def setup(x):
    if len(x) < 5:
        return None
    s, _, _, r = x[:4]
    v = bytearray(heal(r[7])[: 2 * (9120 - 6597)])
    if r[11] != 1:
        v[81] |= 2 if r[11] == 12 else 1
    b = encode(prefix) + encode(x[-1]) + v + new[18240:19448]
    a = list(rows(run(b, seed=s)))
    if a[-1][7] <= 0 or a[-1][1] != 82:
        return None
    hit = next((t[2] for t in a if re.search(r"\|322,672,200,\d+,2\b", t[-1])), None)
    if hit is None or hit + 250 <= a[-1][2]:
        return None
    return s, b, hit + 250 - a[-1][2], a[-1][:15]


def rescue(q):
    (s, b, wait, r), right, lead = q
    extra = keyboard(encode(f"rf{right} f{wait - right - lead} lfj{lead + 72}"))
    v = b + extra
    assert keyboard(v) == v
    a = list(rows(run(v, seed=s)))
    end = a[-1]
    boom = next((t[:10] for t in a if t[2] == r[2] + wait), None)
    return [
        s,
        right,
        lead,
        wait,
        r,
        boom,
        end[:15],
        min(t[3] for t in a if t[0] >= r[0]),
        compact(extra),
    ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(2) as pool:
        found = list(
            filter(
                None, pool.map(setup, json.loads(Path("buteadapt.json").read_text()))
            )
        )
        jobs = list(product(found, range(4, 36, 4), range(1, 24, 4)))
        out = list(pool.map(rescue, jobs))
    ok = [x for x in out if x[6][7] > 0 and x[7] < 640 * 512]
    print(len(found), len(out), len(ok), {x[0] for x in ok}, ok[:1])
    Path("buteretreat-search.json").write_text(json.dumps(out) + "\n")
