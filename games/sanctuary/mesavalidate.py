import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archverify import gates
from dropcenter import new
from keymap import keyboard
from mesapress import aim, src
from run import encode, rows, run
from storyrun import adjust, counted, folder, menu, replay

best = aim((10341, 128))


def pair(seed):
    return [next(rows(run(z, False, seed=seed)))[1:15] for z in (new, best)]


def trial(q):
    swap, shot, finish = q
    v = bytearray(best)
    switch = 2 * (9119 + 18) + 1
    assert v[switch] & 1
    v[switch] &= 254
    v[switch + 2 * swap] |= 1
    for m in (0, 1):
        i = 2 * (9078 + 18) + m
        v[i] |= 128
        v[i + 2 * shot] &= 127
        j = 2 * (10341 + 12) + m
        v[j] &= 127
        v[j + 2 * finish] |= 128
    if q == (0, 0, 0):
        assert v == best
    assert keyboard(v) == v
    return next(rows(run(v, False)))[1:15]


if __name__ == "__main__":
    assert best == encode(Path("mesapress.txt").read_text())
    assert [i for i, (a, b) in enumerate(zip(best, src)) if a != b] == [20706, 20707]
    t = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    a = list(rows(run(best)))
    assert counted(t) == counted(a)
    b = list(rows(run(new)))
    c = list(rows(run(src)))
    first = next(
        ((r[:20], s[:20]) for r, s in zip(a[10987:], b[10975:]) if r[3:20] != s[3:20]),
        None,
    )
    points = [
        (r[:20], p[:20])
        for r, p in zip(a, c)
        if r[0] in (10572, 10662, 10881, 10912, 10987)
    ]
    cases = list(product(range(-2, 3), range(-4, 5, 2), range(-2, 3)))
    seeds = range(298001, 298065)
    with ThreadPoolExecutor(3) as pool:
        near = list(zip(cases, pool.map(trial, cases)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    os.environ["HAZARDS"] = "1"
    controls = {k: gates(z) for k, z in {"old": new, "new": best}.items()}
    print(
        t[-1][:15],
        sum(r[0] == 91 for _, r in near),
        {(r[0], r[6]) for group in out.values() for r in group},
        first,
        controls,
    )
    Path("mesavalidate.json").write_text(
        json.dumps(
            {
                "story": t[-1][:15],
                "near": near,
                "seeds": out,
                "controls": controls,
                "points": points,
                "first": first,
            }
        )
        + "\n"
    )
