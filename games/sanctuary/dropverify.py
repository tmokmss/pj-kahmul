import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archshock import brake
from archwindow import new as previous
from dropshot import change, sources
from run import encode, rows, run
from storyrun import adjust, counted, folder, menu, replay

best = encode(Path("dropshot.txt").read_text())


def near(q):
    z = bytearray(brake(q))
    z[20688:20690] = best[20688:20690]
    return next(rows(run(z, False)))[1:15]


def pair(seed):
    return [next(rows(run(z, False, seed=seed)))[1:15] for z in (previous, best)]


if __name__ == "__main__":
    assert best == change((81774, 10344, 132))
    a = list(rows(run(best)))
    b = list(rows(run(brake(sources[81774]))))
    t = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    assert counted(t) == counted(a)
    cases = list(product(*[range(k - 2, k + 3) for k in sources[81774]]))
    seeds = range(295001, 295065)
    with ThreadPoolExecutor(3) as pool:
        window = list(zip(cases, pool.map(near, cases)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    points = [
        (r[:20], p[:20])
        for r, p in zip(a, b)
        if r[0] in (10345, 10477, 10560, 10650, 10869, 10975)
    ]
    print(
        t[-1][:15],
        sum(r[0] == 91 for _, r in window),
        {(r[0], r[6]) for group in out.values() for r in group},
    )
    Path("dropverify.json").write_text(
        json.dumps(
            {"story": t[-1][:15], "near": window, "seeds": out, "points": points}
        )
        + "\n"
    )
