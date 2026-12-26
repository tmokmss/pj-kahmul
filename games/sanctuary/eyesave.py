import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from eyelevel import swap
from eyelinger import change
from run import encode, rows, run
from select_run import compact


def extend(q):
    damage, c = q
    z = (swap(c) if damage == 24 else change(c)) + encode(".64")
    a = list(rows(run(z)))
    finished = next((t for t in a if t[1] == 91), None)
    if finished:
        return [
            damage,
            c,
            finished[:15],
            next(t[:17] for t in a if t[16] == 421 and t[1] == 87),
            finished[0] - len(z) // 2 + 64,
        ]


if __name__ == "__main__":
    jobs = [
        (24, x[1]) for x in json.loads(Path("eyelevel-search.json").read_text()) if x[4]
    ] + [
        (20, x[1])
        for x in json.loads(Path("eyelinger-search.json").read_text())
        if x[0] == 1180
    ]
    with ThreadPoolExecutor(2) as pool:
        out = sorted(filter(None, pool.map(extend, jobs)), key=lambda x: x[2][2])
    for dmg in [20, 24]:
        choices = [x for x in out if x[0] == dmg]
        x = choices[0]
        print(dmg, len(choices), x)
        v = (swap(x[1]) if dmg == 24 else change(x[1])) + encode(".64")
        Path(f"eyesave{dmg}.txt").write_text(compact(v[: 2 * x[2][0]]))
    Path("eyesave.json").write_text(json.dumps(out) + "\n")
