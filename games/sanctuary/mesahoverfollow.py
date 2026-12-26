import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from keymap import keyboard
from mesahoverfastcheck import approach_press, fast, paths
from run import encode, rows, run


def follow(s):
    result, state = approach_press(s, paths)
    if state is None:
        return result[:3]
    start, u = state
    i = start[0]
    v = bytearray(u[: 2 * i] + fast[2 * 11190 : 2 * 11604])
    stats = []
    for change in (False, True):
        if change and (start[3], start[5]) == (84979, -678):
            v[2 * i + 2] = (v[2 * i + 2] & 252) | 1
        attack = bytes(v) + keyboard(encode("uf400"))
        a = list(rows(run(attack, seed=s)))
        assert a[i] == start
        hit = next((p for p in a if p[1] == 82 and p[16] == 501), None)
        if hit is None:
            stats.append([a[min(i + 414, len(a) - 1)][:17], None, None, a[-1][:17]])
            continue
        z = attack[: 2 * hit[0]] + fast[2 * 11604 :]
        b = list(rows(run(z, seed=s)))
        assert b[hit[0]] == hit
        leave = next((p[:17] for p in b if p[1] == 85), None)
        stats.append([a[i + 414][:17], hit[:17], leave, b[-1][:17]])
    return result[:3] + [start[:17], stats]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    for first, name in [(344001, "mesahoverfollow"), (345001, "mesahoverrepeat")]:
        with ThreadPoolExecutor(4) as pool:
            out = list(pool.map(follow, range(first, first + 64)))
        subset = [t for t in out if len(t) == 5]
        print(len(out), len(subset), flush=True)
        for i in range(2):
            print(
                [sum(bool(t[4][i][j]) for t in subset) for j in (1, 2)],
                sum(t[4][i][-1][1] == 87 for t in subset),
                flush=True,
            )
        Path(name + ".json").write_text(json.dumps(out) + "\n")
