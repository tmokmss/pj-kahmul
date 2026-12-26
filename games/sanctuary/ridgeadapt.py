import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from adaptive import cross, live, unpack
from keymap import keyboard
from pressadapt import heal
from pulseverify import winner
from ridgeentry import base, enter
from run import encode, rows, run
from select_run import compact

prefix = compact(winner[:4478])
ref = list(rows(run(winner[:13184])))
moves = unpack(winner)


def trial(seed):
    start = None

    def choose(r, actions):
        nonlocal start
        if r[1] != 81:
            return
        i = r[0]
        if (
            start is None
            and r[-1].startswith("Ended")
            and r[21] == 292
            and (
                i >= 6592
                or r[7] < 30
                or max(abs(r[k] - ref[i][k]) for k in (3, 4)) > 6144
            )
        ):
            start = i
        if start is None:
            return moves[i] if i < 6592 else None
        return unpack(keyboard(encode(cross(r, actions))))[0]

    keys, r = live(prefix, choose, 5300, seed)
    b = encode(keys)
    assert next(rows(run(b, False, seed=seed)))[:15] == r[:15]
    out = [seed, start, r[:15]]
    if r[1] != 82:
        return out
    tail = bytearray(heal(r[7])[: 2 * (9120 - 6597)])
    for skip in (False, True):
        v = bytearray(tail)
        if skip:
            del v[68:76]
        if r[11] != 1:
            v[2 * (36 if skip else 40) + 1] |= 2 if r[11] == 12 else 1
        z = b + v
        assert keyboard(z) == z
        a = list(rows(run(z, seed=seed)))
        gates = [
            next(
                (t[2] - r[2] for t in a if re.search(rf"\|322,{x},\d+,\d+,2\b", t[-1])),
                None,
            )
            for x in (1648, 1792, 1584)
        ]
        out.append([gates, a[-1][:15]])
    out.append(compact(b[4478:]))
    return out


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert enter(base)[13194:18232] == winner[13184:18222]
    with ThreadPoolExecutor(2) as pool:
        data = list(pool.map(trial, range(289001, 289065)))
    ok = [x for x in data if len(x) > 3]
    for i in (3, 4):
        print(
            len(ok),
            [sum(x[i][0][k] is not None for x in ok) for k in range(3)],
            sum(x[i][0][2] == (543 if i == 4 else 547) for x in ok),
        )
    Path("ridgeadapt.json").write_text(json.dumps(data) + "\n")
