import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesafinal import adjust, counted, folder, menu, record, replay
from pressstock import a, change, link, rows, run, swap
from run import encode

best = swap((5, 0, 2))
base = link(change(a[5][2]), 10956)


def compare(seed):
    return [next(rows(run(z, False, seed=seed)))[:15] for z in (record, best)]


def shift(offsets):
    v = bytearray(best)
    for i, d in a[5][2]:
        v[2 * i : 2 * i + 2] = src[2 * i : 2 * i + 2]
    for (i, d), dt in zip(a[5][2], offsets):
        k = 2 * (i + dt)
        v[k] = (v[k] & 115) | d
        v[k + 1] = (v[k + 1] & 127) | (d & 128)
    assert keyboard(v) == v
    return next(rows(run(v, False)))[:17]


if __name__ == "__main__":
    assert best == encode(Path("pressstock.txt").read_text()) == keyboard(best)
    t = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    b = list(rows(run(best)))
    assert counted(t) == counted(b)
    src = change([])
    timing = []
    for z in [base] + [swap((5, 0, j)) for j in range(1, 7)]:
        trace = list(rows(run(z)))
        timing.append(
            [next(r[:17] for r in trace if r[0] == k) for k in (10957, 12207, 13786)]
            + [trace[-1][:17]]
        )
    cases = [q for q in product((-1, 0, 1), repeat=7) if sum(map(abs, q)) <= 2]
    seeds = range(304001, 304065)
    with ThreadPoolExecutor(4) as pool:
        near = list(zip(cases, pool.map(shift, cases)))
        result = dict(zip(seeds, pool.map(compare, seeds)))
    print(
        t[-1][:15],
        [(s[2][14], s[-1][1]) for s in timing],
        len(cases),
        sum(s[1] == 91 for _, s in near),
        {(r[1], r[7]) for p in result.values() for r in p},
    )
    Path("pressstockcheck.json").write_text(
        json.dumps(
            {"story": t[-1][:15], "timing": timing, "near": near, "seeds": result}
        )
        + "\n"
    )
