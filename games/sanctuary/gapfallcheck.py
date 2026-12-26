import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gapfall import fall, v
from keymap import keyboard
from run import encode, rows, run

winner = encode(Path("gapfall.txt").read_text())


def timing(c):
    l, t, n = c
    b = fall((0, l, 10022, t, n))
    return [c, next(rows(run(b, False)))[:15]]


def seed(s):
    return [next(rows(run(b, False, seed=s)))[:15] for b in (v, winner)]


def checkpoints(b):
    a = list(rows(run(b)))
    return {
        "bombs": [
            next(
                p[:9]
                for p in a
                if any(
                    s.startswith(f"322,{x},184,") and s.strip().endswith(",2")
                    for s in p[-1].split("|")
                )
            )
            for x in [368, 336]
        ],
        "events": [
            next(
                p[:9] for p in a if p[1] == 82 and p[-1].startswith(f"Running({event},")
            )
            for event in [901, 390]
        ],
        "damage": [p[:9] for p in a[9000:10225] if p[7] < a[p[0] - 1][7]],
        "result": a[-1][:15],
    }


if __name__ == "__main__":
    assert winner == fall((0, 10004, 10022, 10111, 7)) == keyboard(winner)
    assert all(x & 3 != 3 and x & 12 != 12 for x in winner[::2])
    seeds = range(258001, 258065)
    with ThreadPoolExecutor(4) as pool:
        times = list(
            pool.map(
                timing, product(range(10002, 10007), range(10109, 10114), range(5, 10))
            )
        )
        other = dict(zip(seeds, pool.map(seed, seeds)))
    os.environ["HAZARDS"] = "1"
    print(
        Counter(r[2] for c, r in times if r[1] == 91),
        Counter((p[1], q[1]) for p, q in other.values()),
    )
    Path("gapfallcheck.json").write_text(
        json.dumps(
            {
                "timing": times,
                "seeds": other,
                "before": checkpoints(v),
                "after": checkpoints(winner),
            }
        )
        + "\n"
    )
