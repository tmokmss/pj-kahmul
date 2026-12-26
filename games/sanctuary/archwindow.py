import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archpixel import coast
from archverify import gates
from run import encode, rows, run
from storyrun import adjust, counted, folder, menu, replay

old = encode(Path("archfollow.txt").read_text())
new = encode(Path("archpixel.txt").read_text())


def pair(seed):
    return [next(rows(run(z, False, seed=seed)))[1:15] for z in (old, new)]


def vary(q):
    release, i, j = q
    z = bytearray(coast(((4, (9194, 9195, 9204)), i, j)))
    z[2 * 9412] |= 1
    if release:
        z[2 * release] &= 254
    return bytes(z)


def trial(q):
    return next(rows(run(vary(q), False)))[1:15]


if __name__ == "__main__":
    assert new == vary((9412, 9753, 9772))
    t = replay(menu(adjust(new)), (folder / "door.dat").read_bytes())
    assert counted(t) == counted(list(rows(run(new))))
    releases = [0, *range(9406, 9415)]
    cases = list(product(releases, range(9751, 9756), range(9770, 9775)))
    seeds = range(294001, 294065)
    with ThreadPoolExecutor(3) as pool:
        near = list(zip(cases, pool.map(trial, cases)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    os.environ["HAZARDS"] = "1"
    controls = {k: gates(z) for k, z in {"old": old, "new": new}.items()}
    points = {}
    for k in releases:
        a = list(rows(run(vary((k, 9753, 9772)))))
        points[k] = [
            r[:15] + [r[-1].split("|")[0]]
            for r in a
            if r[0] in (9414, 9459, 9460, 9696, 9699, 9700, 9701, 9716, 9776)
        ]
    print(
        t[-1][:15],
        [q for q, r in near if r[0] == 91],
        {r[0] for group in out.values() for r in group},
        controls,
    )
    Path("archwindow.json").write_text(
        json.dumps(
            {
                "story": t[-1][:15],
                "near": near,
                "seeds": out,
                "controls": controls,
                "points": points,
            }
        )
        + "\n"
    )
