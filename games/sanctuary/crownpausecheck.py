import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownpause import keyboard, omit, rows, run, src
from pressstockcheck import adjust, best, counted, encode, folder, menu, replay

wing = omit((14138, 8))


def trial(q):
    z = omit(q)
    return next(rows(run(z, False)))[:17]


def compare(seed):
    return [next(rows(run(z, False, seed=seed)))[:15] for z in (best, wing)]


if __name__ == "__main__":
    assert wing == keyboard(wing) == encode(Path("crownpause.txt").read_text())
    t = replay(menu(adjust(wing)), (folder / "door.dat").read_bytes())
    a = list(rows(run(wing)))
    assert counted(t) == counted(a)
    traces = []
    for z in [best, src, wing]:
        b = list(rows(run(z)))
        hits = [r[:17] for r in b if r[0] > 13775 and r[7] != b[r[0] - 1][7]]
        boss = next(r[:17] for r in b if r[-1].startswith("WaitTicks(900,"))
        traces.append([boss, hits, b[-1][:17]])
    jobs = list(product(range(14133, 14144), range(3, 14)))
    seeds = range(307001, 307065)
    with ThreadPoolExecutor(4) as pool:
        near = list(zip(jobs, pool.map(trial, jobs)))
        data = dict(zip(seeds, pool.map(compare, seeds)))
    print(
        t[-1][:15],
        len(near),
        sum(r[1] == 91 for q, r in near),
        {(r[1], r[7]) for group in data.values() for r in group},
    )
    Path("crownpausecheck.json").write_text(
        json.dumps({"story": t[-1][:15], "traces": traces, "near": near, "seeds": data})
        + "\n"
    )
