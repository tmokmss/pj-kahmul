import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesatiming import shoot
from run import rows, run
from select_run import compact


def trace(q):
    z = shoot(q)
    assert keyboard(z) == z
    a = list(rows(run(z[: 2 * 10154]).split("@ 9750 ", 1)[1]))
    events = [
        [r[0], r[2], re.findall(r"\|316,\d+,\d+,\d+,0\b", r[-1])]
        for r in a
        if "|316," in r[-1]
    ]
    return [
        q,
        events,
        [
            next((p[2] for p in a if re.search(rf"\|322,{x},184,\d+,2\b", p[-1])), None)
            for x in (368, 336)
        ],
    ]


def trial(s):
    return next(rows(run(z, False, seed=s)))[1:15]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    z = shoot((1, 9764, 9783))[: 2 * 9766]
    a = list(rows(run(z)))
    local = [
        [r[0], r[2], re.findall(r"\|(?:309|316),59\d,1[78]\d,\d+,\d+", r[-1])]
        for r in a
        if 2971 <= r[2] <= 2975
    ]
    assert "|316,590,177,996,0" in a[-2][-1] and "|316,590,177,996,0" not in a[-1][-1]
    obs = json.loads(Path("mesaimpact.json").read_text())["1"]
    assert [2973, 316, 302384, 91088, 30, 295934, 86224, 0] in obs["HIT"]
    assert [2974, 3, 33, 295934, 86224, 0, 0] in obs["ARC"]
    jobs = list(product(range(4), range(9760, 9769), [9783]))
    seeds = range(283001, 283033)
    with ThreadPoolExecutor(3) as pool:
        data = list(pool.map(trace, jobs))
        out = dict(zip(seeds, pool.map(trial, seeds)))
    print(
        local,
        {r[0] for r in out.values()},
        sum(any("|316,590,177,996,0" in p[-1] for p in x[1]) for x in data),
    )
    Path("buteimpact.txt").write_text(compact(z))
    Path("buteimpact.json").write_text(
        json.dumps({"local": local, "near": data, "seeds": out}) + "\n"
    )
