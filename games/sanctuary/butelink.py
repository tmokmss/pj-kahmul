import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from butepress import base, change
from buterng import pause
from keymap import keyboard
from run import rows, run
from select_run import compact
from stairverify import winner
from storyrun import adjust, counted, folder, menu, replay

z = change((10450, 24))


def sync(data):
    return data[:21996] + data[21994:]


def near(q):
    i, j, k = q
    data = bytearray(pause((2, i, j, k, 4)))
    data[20896:20944] = z[20896:20944]
    return next(rows(run(sync(data), False)))[1:16]


def pair(seed):
    return [next(rows(run(b, False, seed=seed)))[1:15] for b in (winner, sync(z))]


def detail(b):
    a = list(rows(run(b)))
    bombs = [
        next(
            (
                t[2]
                for t in a
                if re.search(rf"\|322,{x},{200 if x == 672 else 184},\d+,2\b", t[-1])
            ),
            None,
        )
        for x in (864, 672, 368, 336)
    ]
    return [
        bombs,
        next((r[:17] for r in a if r[1] == 82 and r[16] == 501), None),
        a[-1][:17],
    ]


if __name__ == "__main__":
    b = sync(z)
    assert keyboard(b) == b
    Path("butelink.txt").write_text(compact(b))
    a = list(rows(run(b)))
    old = list(rows(run(winner)))
    t = replay(menu(adjust(b)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(t)
    diff = next(
        (
            (u[:20], w[:20])
            for u, w in zip(old[11209:], a[11208:])
            if u[3:20] != w[3:20]
        ),
        None,
    )
    cases = list(product(range(9763, 9768), range(9783, 9788), range(9716, 9721)))
    seeds = range(284001, 284065)
    with ThreadPoolExecutor(2) as pool:
        trials = list(zip(cases, pool.map(near, cases)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    os.environ["HAZARDS"] = "1"
    controls = {
        "old": winner,
        "new": b,
        "unshifted": z,
        "continuous": sync(base),
        "late": b[:18240] + winner[18240:18294] + b[18294:],
        "no_pause": b[:19432] + winner[19436:19444] + b[19440:],
    }
    result = {k: detail(v) for k, v in controls.items()}
    print(
        t[-1][:15],
        diff,
        sum(r[0] == 91 for _, r in trials),
        {r[0] for pair_data in out.values() for r in pair_data},
    )
    print([(k, v[0], v[-1][1:3]) for k, v in result.items()])
    Path("butelink-verify.json").write_text(
        json.dumps(
            {
                "story": t[-1][:15],
                "diff": diff,
                "near": trials,
                "seeds": out,
                "controls": result,
            }
        )
        + "\n"
    )
