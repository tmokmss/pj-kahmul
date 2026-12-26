import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archammo import shoot
from archsync import src, sync, winner
from keymap import keyboard
from run import encode, rows, run
from storyrun import adjust, counted, folder, menu, replay

best = encode(Path("archammo.txt").read_text())


def gates(z):
    assert keyboard(z) == z
    a = list(rows(run(z)))
    targets = [
        (1648, 56),
        (1792, 136),
        (1584, 200),
        (864, 184),
        (672, 200),
        (368, 184),
        (336, 184),
    ]
    hits = [
        next((t[2] for t in a if re.search(rf"\|322,{x},{y},\d+,2\b", t[-1])), None)
        for x, y in targets
    ]
    land = next(
        (
            t[:15]
            for t in a
            if t[1] == 82
            and t[2] > 2040
            and t[10] & 8
            and 1565 * 512 < t[3] < 1604 * 512
            and t[4] > 140 * 512
        ),
        None,
    )
    return [hits, land, a[-1][:17]]


def trial(q):
    rise, turn, jump = q
    z = bytearray(sync((rise, turn, jump, 6)))
    z[18242:18244] = best[18242:18244]
    return next(rows(run(z, False)))[1:15]


def pair(s):
    return [next(rows(run(z, False, seed=s)))[1:15] for z in (winner, best)]


if __name__ == "__main__":
    assert best == shoot((0, 9121, 4))
    early = sync((8060, 8128, 8249, 6))
    assert [i for i, (x, y) in enumerate(zip(best, early)) if x != y] == [18242, 18243]
    a = list(rows(run(best)))
    b = list(rows(run(winner)))
    t = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(t)
    diff = next(
        ((r[:20], p[:20]) for r, p in zip(a[10565:], b[10567:]) if r[3:20] != p[3:20]),
        None,
    )
    cases = list(product(range(8058, 8063), range(8126, 8131), range(8247, 8252)))
    seeds = range(292001, 292065)
    with ThreadPoolExecutor(2) as pool:
        near = list(zip(cases, pool.map(trial, cases)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    os.environ["HAZARDS"] = "1"
    controls = {
        k: gates(z)
        for k, z in {"old": winner, "landing": src, "turn": early, "new": best}.items()
    }
    print(
        t[-1][:15],
        diff,
        sum(r[0] == 91 for _, r in near),
        {r[0] for group in out.values() for r in group},
    )
    print([(k, v[0], v[-1][1:3]) for k, v in controls.items()])
    Path("archverify.json").write_text(
        json.dumps(
            {
                "story": t[-1][:15],
                "diff": diff,
                "near": near,
                "seeds": out,
                "controls": controls,
            }
        )
        + "\n"
    )
