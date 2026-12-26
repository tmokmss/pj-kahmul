import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curvejoin import join
from run import encode, rows, run
from select_run import compact
from storyrun import adjust, counted, folder, keyboard, menu, replay

v = encode(Path("curvejoin.txt").read_text())


def check(c):
    t, h, n, g, o = c
    b = join(([t, h, n], g, o))
    r = next(rows(run(b, False)))
    return [c, r[1], r[2], r[7]]


def seed(s):
    return next(rows(run(v, False, seed=s)))[:15]


if __name__ == "__main__":
    assert keyboard(v) == v and all(x & 3 != 3 and x & 12 != 12 for x in v[::2])
    assert join(([839, 1, 29], 4, 0)) == v
    a = list(rows(run(v)))
    w = menu(adjust(v))
    s = replay(w, (folder / "door.dat").read_bytes())
    assert counted(s) == counted(a) and s[-1][1] == 91 and keyboard(w) == w
    Path("story5910.txt").write_text(compact(w))
    seeds = range(263001, 263065)
    with ThreadPoolExecutor(4) as pool:
        cases = list(
            pool.map(
                check,
                product(
                    range(837, 842), [1, 2, 3], range(27, 32), range(3, 6), range(-1, 2)
                ),
            )
        )
        trials = dict(zip(seeds, pool.map(seed, seeds)))
    print(
        len(cases),
        sum(r[1] == 91 for r in cases),
        sum(r[1] == 91 and r[2] == 5910 for r in cases),
        sum(r[1] == 81 for r in trials.values()),
        s[-1][:9],
    )
    print(sorted((r[2], r[0]) for r in cases if r[1] == 91)[:3])
    Path("curvecheck.json").write_text(
        json.dumps({"timing": cases, "seeds": trials, "story": s[-1][:15]}) + "\n"
    )
