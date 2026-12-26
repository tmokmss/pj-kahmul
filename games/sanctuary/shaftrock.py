import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from adaptive import unpack
from shaftadapt import (
    compact,
    cross,
    encode,
    fast,
    keyboard,
    live,
    moves,
    ref,
    rows,
    run,
)


def crossing(job):
    s, near, height = job
    start = None

    def choose(r, actions):
        nonlocal start
        if r[1] != 81:
            return
        i = r[0]
        if start is None and r[-1].startswith("Ended") and r[21] == 292:
            danger = (
                near > 0
                and r[9] < 20
                and any(
                    -8 < int(x) - r[3] / 512 < near and 0 < r[4] / 512 - int(y) < 96
                    for x, y in re.findall(r"\|279,(-?\d+),(-?\d+),\d+,100", r[-1])
                )
            )
            if (
                i >= 6589
                or r[7] < 30
                or max(abs(r[k] - ref[i][k]) for k in (3, 4)) > 6144
                or danger
            ):
                start = i
        if start is None:
            return moves[i] if i < 6589 else None
        return unpack(keyboard(encode(cross(r, actions, height=height))))[0]

    keys, r = live(compact(fast[:4472]), choose, 5300, s)
    assert next(rows(run(encode(keys), False, seed=s)))[:15] == r[:15]
    return [s, start, r[:15]], encode(keys)


def trial(job):
    return crossing(job)[0]


def compare(pool, seeds, params):
    out = []
    for near, height in params:
        data = list(pool.map(trial, [(s, near, height) for s in seeds]))
        ok = [r for _, _, r in data if r[1] == 82]
        row = [
            -len(ok),
            -sum(r[7] for r in ok),
            sum(r[2] for r in ok),
            near,
            height,
            data,
        ]
        print(row[:5], flush=True)
        out.append(row)
    return sorted(out)


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        train = compare(
            pool,
            range(311001, 311033),
            [(x, h) for x in [0, 32, 64, 112] for h in [10, 11, 12]],
        )
        test = compare(
            pool,
            range(312001, 312065),
            [(0, 11), next(tuple(r[3:5]) for r in train if r[3:5] != [0, 11])],
        )
    Path("shaftrock.json").write_text(json.dumps({"train": train, "test": test}) + "\n")
