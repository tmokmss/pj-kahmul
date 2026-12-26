import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastarcjoin import arc
from blastdrift import base
from keymap import keyboard
from run import encode, rows, run
from storyrun import adjust, counted, folder, menu, replay


def seed(s):
    return [next(rows(run(v, False, seed=s)))[1:8] for v in inputs]


def near(q):
    j, t, f = q
    v = arc((((7745, 7753, 5, 16), 8013, 7, 15), j, t, f, 6)) + base[2 * 8085 :]
    return next(rows(run(v, False)))[1:15]


def timing(v):
    a = list(rows(run(v)))
    return [
        next(r[2] for r in a if re.search(rf"\|322,{x},\d+,\d+,2\b", r[-1]))
        for x in [1648, 1792, 1584, 864, 672, 368, 336]
    ]


if __name__ == "__main__":
    inputs = [base] + [
        encode(Path(n + ".txt").read_text()) for n in ["blastarcjoin", "blastarcfast"]
    ]
    story = []
    for b in inputs[1:]:
        assert b == keyboard(b)
        t = replay(menu(adjust(b)), (folder / "door.dat").read_bytes())
        assert counted(t) == counted(list(rows(run(b))))
        story.append(t[-1][:15])
    jobs = list(product(range(7874, 7879), range(7929, 7934), range(8053, 8058)))
    seeds = range(274001, 274065)
    with ThreadPoolExecutor(4) as pool:
        trials = list(zip(jobs, pool.map(near, jobs)))
        out = dict(zip(seeds, pool.map(seed, seeds)))
    os.environ["HAZARDS"] = "1"
    bombs = [timing(v) for v in inputs]
    print(
        story,
        bombs,
        sum(r[0] == 91 for q, r in trials),
        {r[0] for group in out.values() for r in group},
    )
    Path("blastarccheck.json").write_text(
        json.dumps({"story": story, "bombs": bombs, "near": trials, "seeds": out})
        + "\n"
    )
