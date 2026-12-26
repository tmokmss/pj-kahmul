import itertools
import os

from driftrock import src, z
from driftrockjoin import Path, ThreadPoolExecutor, join, json, new, rows, run
from pulsefinishcheck import (
    adjust,
    counted,
    encode,
    folder,
    keyboard,
    menu,
    replay,
)

best = join((0, 6073, 0, 6322), 6801)


def compare(s):
    out = []
    for v in [new, best]:
        a = list(rows(run(v, seed=s)))
        b = [r for r in a if r[1] == 81]
        out.append([a[-1][:15], max(y[3] - x[3] for x, y in itertools.pairwise(b))])
    return out


def observe(v):
    a = list(rows(run(v[: 2 * 6250])))
    return [
        [
            r[0],
            r[2],
            r[3],
            r[4],
            r[7],
            r[21],
            [t for t in r[-1].split("|") if t.startswith("279,")],
        ]
        for r in a
        if r[2] in [1419, 1507] and r[2] != a[r[0] - 1][2]
    ]


if __name__ == "__main__":
    assert best == keyboard(best) == encode(Path("driftjoin.txt").read_text())
    a = list(rows(run(best)))
    t = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(t)
    b = list(rows(run(new)))
    first = 1 + max(i for i in range(6589, len(b)) if b[i][3:20] != a[i + 212][3:20])
    print(t[-1][:15], first, flush=True)
    seeds = range(325001, 325065)
    with ThreadPoolExecutor(4) as pool:
        fixed = dict(zip(seeds, pool.map(compare, seeds)))
    os.environ["HAZARDS"] = "1"
    obs = [observe(v) for v in [new, z, src, best]]
    print(
        {(r[0][1], r[0][7]) for pair in fixed.values() for r in pair},
        max(r[1] for pair in fixed.values() for r in pair),
    )
    Path("driftrockcheck.json").write_text(
        json.dumps({"story": t[-1][:15], "match": first, "fixed": fixed, "rock": obs})
        + "\n"
    )
