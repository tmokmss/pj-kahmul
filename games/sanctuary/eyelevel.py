import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from eyedevil import aim
from keymap import keyboard
from run import rows, run
from select_run import compact

inputs = [aim((14540, 8, 0)), aim((14666, 8, 4))]


def swap(q):
    n, i, j, d = q
    z = bytearray(inputs[n])
    z[2 * i + 1] |= d
    z[2 * j + 1] |= 3 - d
    assert z == keyboard(z)
    return bytes(z)


def test(q):
    z = swap(q)
    a = list(rows(run(z[: 2 * 14960]).split("@ 14800 ", 1)[1]))
    r = a[-1]
    hp = [int(t.split(",")[3]) for t in r[-1].split("|") if t.startswith("342,")]
    if not hp:
        return
    dmg = sum(max(0, x - 899) for x in hp)
    end = next(rows(run(z, False)))[:17] if not dmg or r[16] >= 400 else None
    return [dmg, q, hp, r[:17], end]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (n, i, j, d)
        for n, i, j, d in product(
            [0, 1], range(14798, 14810), range(14805, 14819), [1, 2]
        )
        if i < j
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("eyelevel-search.json").write_text(json.dumps(out) + "\n")
    full = [x for x in out if x[4] and x[4][1] == 91]
    if full:
        Path("eyelevel.txt").write_text(
            compact(swap(min(full, key=lambda x: x[4][2])[1]))
        )
