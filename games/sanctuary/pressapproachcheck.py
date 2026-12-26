import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastarccheck import timing
from keymap import keyboard
from pressapproach import alter, inputs
from run import encode, rows, run
from storyrun import adjust, counted, folder, menu, replay


def vary(q):
    n, i, d = q
    v = alter((n, i, d))
    assert keyboard(v) == v
    return next(rows(run(v, False)))[1:15]


def pair(s):
    return [next(rows(run(v, False, seed=s)))[1:15] for v in (old, b)]


if __name__ == "__main__":
    b = encode(Path("pressapproach.txt").read_text())
    old = encode(Path("blastarcdoor.txt").read_text())
    assert b == keyboard(b) == alter((0, 10448, 136))
    a = list(rows(run(b)))
    baseline = list(rows(run(inputs[0])))
    t = replay(menu(adjust(b)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(t)
    jobs = list(product([0, 2], range(10440, 10457), [0, 128, 132, 136]))
    seeds = range(276001, 276065)
    with ThreadPoolExecutor(4) as pool:
        trials = list(zip(jobs, pool.map(vary, jobs)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    os.environ["HAZARDS"] = "1"
    bombs = timing(b)
    diff = [
        (i, u[:19], w[:19])
        for i, (u, w) in enumerate(zip(baseline, a))
        if i <= 10992 and u[3:19] != w[3:19]
    ]
    print(
        t[-1][:15],
        bombs,
        sum(r[0] == 91 for q, r in trials),
        {r[0] for group in out.values() for r in group},
        diff[:1],
    )
    Path("pressapproachcheck.json").write_text(
        json.dumps(
            {
                "story": t[-1][:15],
                "bombs": bombs,
                "near": trials,
                "seeds": out,
                "diff": diff,
            }
        )
        + "\n"
    )
