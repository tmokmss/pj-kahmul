import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from ridgeentry import base, enter
from run import encode, rows, run
from storyrun import adjust, counted, folder, menu, replay

winner = encode(Path("ridgepair.txt").read_text())


def variant(q):
    start, i, j = q
    z = bytearray(base[: 2 * start] + base[13270:])
    for k in (i, j):
        a = 2 * (k + start - 6631)
        z[a] &= 127
        z[a + 1] &= 127
    assert keyboard(z) == z
    return bytes(z)


def trial(q):
    return next(rows(run(variant(q), False)))[1:16]


def pair(seed):
    return [next(rows(run(b, False, seed=seed)))[1:15] for b in (base, winner)]


def detail(b):
    a = list(rows(run(b)))
    gates = [
        next((r[2] for r in a if re.search(rf"\|322,{x},\d+,\d+,2\b", r[-1])), None)
        for x in (1648, 1792, 1584, 864, 672, 368, 336)
    ]
    return [gates, [r[:15] for r in a if 6631 <= r[0] <= 6636], a[-1][:16]]


if __name__ == "__main__":
    assert winner == variant((6631, 9128, 9362))
    a = list(rows(run(winner)))
    t = replay(menu(adjust(winner)), (folder / "door.dat").read_bytes())
    assert counted(t) == counted(a)
    cases = list(product(range(6629, 6634), range(9126, 9131), range(9360, 9365)))
    seeds = range(287001, 287065)
    with ThreadPoolExecutor(2) as pool:
        near = list(zip(cases, pool.map(trial, cases)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    os.environ["HAZARDS"] = "1"
    controls = {}
    for cut, one, two in product((0, 1), repeat=3):
        z = bytearray(enter(base) if cut else base)
        for k, skip in ((9132, one), (9366, two)):
            if skip:
                i = 2 * (k - 4 * cut)
                z[i] &= 127
                z[i + 1] &= 127
        controls[f"{cut}{one}{two}"] = detail(z)
    print(
        t[-1][:15],
        sum(r[0] == 91 for _, r in near),
        {r[0] for group in out.values() for r in group},
    )
    print([(k, v[0], v[-1][1:3]) for k, v in controls.items()])
    Path("ridgeverify.json").write_text(
        json.dumps(
            {"story": t[-1][:15], "near": near, "seeds": out, "controls": controls}
        )
        + "\n"
    )
