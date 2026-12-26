import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownalignseed import best
from crowntailfinish import v
from crowntailsave import pts
from crowntailsecond import change
from flarecheck import adjust, counted, folder, menu, replay
from keymap import keyboard
from run import rows, run

original = change(pts[5819][0])
groups = [(14627, 14635), (15133, 15139), (15165, 15177), (15241, 15247)]


def replay_input(z):
    assert keyboard(z) == z
    return next(rows(run(z + bytes(120), False)))[:17]


def control(mask):
    z = bytearray(best)
    for j, (a, b) in enumerate(groups):
        if mask >> j & 1:
            z[2 * a : 2 * b] = original[2 * a : 2 * b]
    trace = list(rows(run(z + bytes(120))))
    return [
        mask,
        [trace[i][:19] for i in (14636, 15170, 15311, 15941) if i < len(trace)],
        trace[-1][:17],
    ]


def near(q):
    z = bytearray(best)
    for i, d in zip((15133, 15165, 15176, 15241), q, strict=True):
        k = 2 * i + 1
        m = z[k] & 3
        z[k] &= 252
        z[k + 2 * d] |= m
    return [q, replay_input(z)]


if __name__ == "__main__":
    assert best == v[: len(best)]
    a = list(rows(run(best)))
    b = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5807]
    with ThreadPoolExecutor(3) as pool:
        controls = list(pool.map(control, range(16)))
        out = list(pool.map(near, product(range(-2, 3), repeat=4)))
    print(
        b[-1][:9],
        len(out),
        sum(t[1][1] == 91 for t in out),
        sum(t[1][1:3] == [91, 5807] for t in out),
        [t[0] for t in controls if t[-1][1:3] == [91, 5807]],
    )
    Path("crownaligncheck.json").write_text(
        json.dumps(
            {"story": b[-1][:19], "groups": groups, "controls": controls, "near": out}
        )
        + "\n"
    )
