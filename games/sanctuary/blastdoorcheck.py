import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastarccheck import timing
from blastarcdoor import join
from blastarcseed import control
from blastdrift import base
from keymap import keyboard
from run import encode, rows, run
from storyrun import adjust, counted, folder, menu, replay


def near(q):
    a, t, h = q
    v = control((a, t, h))
    v = v[: 2 * 11210] + base[2 * 11002 :]
    r = next(rows(run(v, False)))
    return r[1:15]


def pair(s):
    return [next(rows(run(v, False, seed=s)))[1:15] for v in (base, b)]


if __name__ == "__main__":
    b = encode(Path("blastarcdoor.txt").read_text())
    assert b == keyboard(b) == join((13, 9487, 13))
    a = list(rows(run(b)))
    t = replay(menu(adjust(b)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(t)
    jobs = list(product([13, 14], range(9487, 9496), range(9, 18)))
    seeds = range(275001, 275065)
    with ThreadPoolExecutor(4) as pool:
        trials = list(zip(jobs, pool.map(near, jobs)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    os.environ["HAZARDS"] = "1"
    bombs = [timing(v) for v in (base, b)]
    print(
        t[-1][:15],
        bombs,
        sum(r[0] == 91 for q, r in trials),
        {r[0] for group in out.values() for r in group},
    )
    Path("blastdoorcheck.json").write_text(
        json.dumps({"story": t[-1][:15], "bombs": bombs, "near": trials, "seeds": out})
        + "\n"
    )
