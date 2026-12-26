import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archverify import gates
from keymap import keyboard
from mesatandem import tandem
from mesavalidate import best, new
from run import encode, rows, run
from storyrun import adjust, counted, folder, menu, replay

record = tandem((3, 12, 7, 9748, 9768))


def pair(seed):
    return [next(rows(run(z, False, seed=seed)))[1:15] for z in (new, record)]


def trial(q):
    w, i, j = q
    return next(rows(run(tandem((3, w, 7, i, j)), False)))[1:15]


if __name__ == "__main__":
    assert record == encode(Path("mesatandem.txt").read_text()) == keyboard(record)
    t = replay(menu(adjust(record)), (folder / "door.dat").read_bytes())
    a = list(rows(run(record)))
    b = list(rows(run(new)))
    assert counted(t) == counted(a)
    first = next(
        ((r[:20], s[:20]) for r, s in zip(a[10986:], b[10975:]) if r[3:20] != s[3:20]),
        None,
    )
    cases = list(product(range(10, 15), range(9746, 9751), range(9766, 9771)))
    seeds = range(300001, 300065)
    with ThreadPoolExecutor(3) as pool:
        near = list(zip(cases, pool.map(trial, cases)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    os.environ["HAZARDS"] = "1"
    controls = {
        k: gates(z) for k, z in {"old": new, "six": best, "seven": record}.items()
    }
    print(
        t[-1][:15],
        sum(r[0] == 91 for _, r in near),
        {(r[0], r[6]) for group in out.values() for r in group},
        first,
        controls,
    )
    Path("mesafinal.json").write_text(
        json.dumps(
            {
                "story": t[-1][:15],
                "near": near,
                "seeds": out,
                "controls": controls,
                "first": first,
            }
        )
        + "\n"
    )
