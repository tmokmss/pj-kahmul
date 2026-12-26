import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from splashcheck import eyes, z
from splashland import land
from storyrun import adjust, counted, folder, menu, replay

b = encode(Path("splashland.txt").read_text())


def pair(s):
    return [next(rows(run(a, False, seed=s)))[1:15] for a in (z, b)]


def near(q):
    a = land((1, *q, 15581))
    assert keyboard(a) == a
    return next(rows(run(a, False)))[1:15]


def control(q):
    swap, left, shoot = q
    a = bytearray(b)
    for i in (14939, 14940):
        for j, mask, keep in [
            (0, 3, left),
            (0, 128, shoot),
            (1, 128, shoot),
            (1, 3, swap),
        ]:
            k = 2 * i + j
            if not keep:
                a[k] = (a[k] & ~mask) | (z[k] & mask)
    assert keyboard(a) == a
    x = list(rows(run(a)))
    p = next((r for r in x if r[16] == 400), [])
    ammo = next((r[14] for r in x if r[0] > 15000 and r[11] == 10), None)
    return [q, p[:19], ammo, x[-1][:19], eyes(x)[58:70]]


if __name__ == "__main__":
    assert keyboard(b) == b == land((1, 15208, 15522, 15551, 15581))
    a = list(rows(run(b)))
    t = replay(menu(adjust(b)), (folder / "door.dat").read_bytes())
    assert counted(t) == counted(a)
    cases = list(product(range(15206, 15211), range(15520, 15525), range(15549, 15554)))
    seeds = range(281001, 281065)
    with ThreadPoolExecutor(3) as pool:
        controls = list(pool.map(control, product([0, 1], repeat=3)))
        print(
            t[-1][:15],
            [(q, p[:1], ammo, r[1:3]) for q, p, ammo, r, _ in controls],
            flush=True,
        )
        trials = list(zip(cases, pool.map(near, cases)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    print(
        sum(r[0] == 91 for _, r in trials),
        {r[0] for group in out.values() for r in group},
    )
    Path("splashface.json").write_text(
        json.dumps(
            {"story": t[-1][:15], "controls": controls, "near": trials, "seeds": out}
        )
        + "\n"
    )
