import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archfollow import shoot
from archverify import best, gates
from run import encode, rows, run
from storyrun import adjust, counted, folder, menu, replay


def trial(q):
    i, j, k, l = q
    z = shoot((((9188, i, j), 1), k, l))
    return next(rows(run(z, False)))[1:15]


def pair(seed):
    return [next(rows(run(z, False, seed=seed)))[1:15] for z in (best, new)]


if __name__ == "__main__":
    new = encode(Path("archfollow.txt").read_text())
    assert new == shoot((((9188, 9195, 9209), 1), 9753, 9772))
    t = replay(menu(adjust(new)), (folder / "door.dat").read_bytes())
    assert counted(t) == counted(list(rows(run(new))))
    cases = list(product(*[range(i - 1, i + 2) for i in (9195, 9209, 9753, 9772)]))
    seeds = range(293001, 293065)
    with ThreadPoolExecutor(2) as pool:
        near = list(zip(cases, pool.map(trial, cases)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    os.environ["HAZARDS"] = "1"
    controls = {k: gates(z) for k, z in {"old": best, "new": new}.items()}
    print(
        t[-1][:15],
        sum(r[0] == 91 for _, r in near),
        {r[0] for group in out.values() for r in group},
        controls,
    )
    Path("archcheck.json").write_text(
        json.dumps(
            {"story": t[-1][:15], "near": near, "seeds": out, "controls": controls}
        )
        + "\n"
    )
