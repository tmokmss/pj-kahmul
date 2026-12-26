import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from flarecheck import adjust, counted, folder, menu, replay
from keymap import keyboard
from run import encode, rows, run
from salvoarc import base
from salvogem import gem
from salvohop import hop
from salvosave import save, start

new = save((14242, 0))


def compare(s):
    return [next(rows(run(v, False, seed=s)))[:15] for v in (base, new)]


def shift(q):
    v = bytearray(new)
    for i, d in zip((8212, 8237, 14242), q, strict=True):
        if i == 8212:
            for j in range(8210, 8224):
                v[2 * j] = (v[2 * j] & 252) + 2 * (i + d <= j < i + d + 10)
        elif i == 8237:
            for k in (0, 1):
                v[2 * i + k] &= 191
                v[2 * (i + d) + k] |= 64
        else:
            v[2 * i] |= 4
            v[2 * (i + d)] &= 243
    assert keyboard(v) == v
    return next(rows(run(v, False)))[:17]


if __name__ == "__main__":
    assert new == encode(Path("salvosave.txt").read_text())
    a = list(rows(run(new)))
    b = list(rows(run(base)))
    story = replay(menu(adjust(new)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(story)
    controls = []
    for v in [base, hop((10, 3, 8237, 1)), gem((8493, 0)), start, new]:
        r = list(rows(run(v)))
        controls.append(
            [
                r[i + (v == base)][:19]
                for i in (8244, 8494, 9389, 9464, 10981, 15153, 15259, 15966)
                if i < len(r)
            ]
            + [r[-1][:19]]
        )
    assert all(r[3:15] == b[r[0] + 1][3:15] for r in a[8494:9367])
    ammo = {}
    for name, v in [("before", start), ("after", new)]:
        ammo[name] = [
            next(rows(run(v[: 2 * i] + encode("p"), False)))[11:15]
            for i in range(15172, 15177)
        ]
    assert [p[3] for p in ammo["before"]] == [8] * 5
    assert [p[3] for p in ammo["after"]] == [8, 8, 9, 9, 9]
    arm = list(rows(run(start)))
    assert all(
        x[3:7] == y[3:7] for x, y in zip(arm[14242:15176], a[14242:15176], strict=True)
    )
    seeds = range(332001, 332065)
    jobs = list(product(range(-2, 3), repeat=3))
    with ThreadPoolExecutor(4) as pool:
        fixed = dict(zip(seeds, pool.map(compare, seeds)))
        near = list(zip(jobs, pool.map(shift, jobs)))
    print(
        story[-1][:15],
        {(p[1], p[7]) for group in fixed.values() for p in group},
        [(q, r[2]) for q, r in near if r[1] == 91],
    )
    Path("salvocontrol.json").write_text(
        json.dumps(
            {
                "story": story[-1][:19],
                "controls": controls,
                "ammo": ammo,
                "fixed": fixed,
                "near": near,
            }
        )
        + "\n"
    )
