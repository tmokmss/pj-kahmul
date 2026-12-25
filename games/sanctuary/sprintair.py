import json
from pathlib import Path

from run import rows, run
from select_run import compact
from sprintgate import approach, base


def walk():
    states = {(0, 0): b""}
    for i in range(39):
        step = {}
        for (x, v), s in states.items():
            for k in (2, 0):
                w = max(0, v + (85 if k and v < 812 else 0) - 51)
                y = x + (w if w > 51 else 0)
                if y + (38 - i) * 834 >= 207152 - 185858 - 1200:
                    step.setdefault((y, w), s + bytes([k]))
        states = step
    return states


def build(z):
    t, _x, c, s = z
    b = bytearray(approach(c)[: 2 * (7873 + t)] + base[15984:])
    for j, k in enumerate(s):
        p = 2 * (8982 + t - 119 + j)
        b[p] = b[p] & 252 | k
    return b


if __name__ == "__main__":
    cases = [
        z
        for z in json.loads(Path(".local/sprintgate").read_text())[0]
        if z[0] <= 110 and z[2][2] == 50
    ]
    wanted = {x for t, x, c in cases}
    airs = {}
    for n in range(7):
        v = 816 - 32 * n
        states = {(0, v): b""}
        for i in range(31):
            step = {}
            for (x, u), s in states.items():
                for k in (2, 0, 1):
                    w = u + (32 if k == 2 and u < 812 else -32 if k == 1 else 0)
                    if w < 620:
                        continue
                    step.setdefault((x + w, w), s + bytes([k]))
            states = step
        airs[v] = {x: s for (x, u), s in states.items() if u == 816}
    options = {}
    for (dx, v), s in walk().items():
        for x in wanted:
            a = airs.get(v, {}).get(232448 - dx - x)
            if a:
                options.setdefault(x, []).append(s + a)
    print({x: len(o) for x, o in options.items()})
    out = []
    for t, x, c in cases:
        for s in options.get(x, [])[:3]:
            z = t, x, c, list(s)
            b = build(z)
            a = next(rows(run(b[: 2 * (9052 + t - 119)], False)))
            r = next(rows(run(b, False)))
            out.append((-r[1], r[2], a[3], a[5], z))
    out.sort()
    print(len(out), [z[:4] for z in out[:3]])
    Path(".local/sprintair").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        Path("sprintair.txt").write_text(compact(build(out[0][-1])))
