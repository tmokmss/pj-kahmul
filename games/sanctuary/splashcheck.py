import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownpulse import v
from keymap import keyboard
from run import encode, rows, run
from splashstep import step
from storyrun import adjust, counted, folder, menu, replay

z = encode(Path("splashstep.txt").read_text())


def pair(s):
    return [next(rows(run(b, False, seed=s)))[1:15] for b in (v, z)]


def near(q):
    b = step((0, *q, 15582))
    assert keyboard(b) == b
    return next(rows(run(b, False)))[1:15]


def eyes(a):
    return [
        [
            r[0],
            r[2],
            r[16],
            r[17],
            list(map(int, re.findall(r"\|342,\d+,\d+,(\d+)", r[-1]))),
        ]
        for r in a
        if 14881 <= r[0] <= 14953
    ]


if __name__ == "__main__":
    assert keyboard(z) == z == step((0, 15207, 15523, 15557, 15582))
    a = list(rows(run(z)))
    old = list(rows(run(v)))
    t = replay(menu(adjust(z)), (folder / "door.dat").read_bytes())
    assert counted(t) == counted(a)
    control = z[: 2 * 14881] + v[2 * 14881 : 2 * 14885] + z[2 * 14885 :]
    ctr = list(rows(run(control)))
    jobs = list(product(range(15205, 15210), range(15521, 15526), range(15555, 15560)))
    seeds = range(280001, 280065)
    with ThreadPoolExecutor(4) as pool:
        trials = list(zip(jobs, pool.map(near, jobs)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    print(
        t[-1][:15],
        ctr[-1][:19],
        sum(r[0] == 91 for _, r in trials),
        {r[0] for group in out.values() for r in group},
    )
    Path("splashcheck.json").write_text(
        json.dumps(
            {
                "story": t[-1][:15],
                "control": ctr[-1][:19],
                "eyes": [eyes(x) for x in (old, a, ctr)],
                "near": trials,
                "seeds": out,
            }
        )
        + "\n"
    )
