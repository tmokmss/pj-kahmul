import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arccontrol import new
from flarecheck import adjust, counted, folder, menu, replay
from keymap import keyboard
from orbitfinishjet import v
from run import encode, rows, run

best = encode(Path("orbitfinishjet.txt").read_text())
groups = [
    (14886, 14887),
    (14975,),
    (15029,),
    (15131, 15133),
    (15290,),
    (15297,),
    (15301,),
    (15303,),
]


def control(mask):
    w = bytearray(best)
    for j, indices in enumerate(groups):
        if mask >> j & 1:
            for i in indices:
                w[2 * i : 2 * i + 2] = new[2 * (i + 2) : 2 * (i + 3)]
    assert keyboard(w) == w
    r = next(rows(run(w, False)))
    checks = []
    if mask.bit_count() <= 1:
        a = list(rows(run(w)))
        checks = [
            a[i][:19]
            for i in (14885, 15132, 15167, 15251, 15253, 15319, 15958)
            if i < len(a)
        ]
    return [mask, r[:17], checks]


def nearby(q):
    w = bytearray(best)
    for i, d in zip((14975, 15029, 15290), q, strict=True):
        w[2 * i : 2 * i + 2] = new[2 * (i + 2) : 2 * (i + 3)]
        w[2 * (i + d) : 2 * (i + d) + 2] = best[2 * i : 2 * i + 2]
    assert keyboard(w) == w
    return [q, next(rows(run(w, False)))[:17]]


if __name__ == "__main__":
    assert best == v[: len(best)]
    a = list(rows(run(best)))
    b = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b)
    assert a[-1][1:3] == [91, 5812]
    with ThreadPoolExecutor(4) as p:
        controls = list(p.map(control, range(256)))
        near = list(p.map(nearby, product(range(-2, 3), repeat=3)))
    print(
        b[-1][:10],
        [r[0] for r in controls if r[1][1] == 91],
        [q for q, r in near if r[1] == 91],
    )
    Path("orbitjetcheck.json").write_text(
        json.dumps(
            {"story": b[-1][:19], "groups": groups, "controls": controls, "near": near}
        )
        + "\n"
    )
