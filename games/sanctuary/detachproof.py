import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from detachdoor import door, starts, v
from detachwing import flight, land, setup
from keymap import keyboard
from run import encode, rows, run

winner = encode(Path("detachdoor.txt").read_text())


def seed(s):
    data = []
    for w in [v, winner]:
        a = list(rows(run(w, seed=s)))
        data.append([next((r[2] for r in a if r[1] == 82), None), a[-1][:8]])
    return data


def timing(t):
    h, n, d = t
    b = door((4, 11, h, n))
    i = len(starts[4, 11]) // 2 + h + 1 + n
    b = b[: 2 * i] + keyboard(
        encode(f"rf{d} df45 ldf500") if d else encode("df45 ldf500")
    )
    z = next((r for r in rows(run(b)) if r[1] == 82), None)
    if z:
        return [t, z[:8], next(rows(run(b[: 2 * z[0]] + v[6758:-100], False)))[:8]]
    return [t, None, None]


if __name__ == "__main__":
    w = setup(1)
    for h, n in [(1, 26), (15, 50), (3, 22), (1, 18), (15, 34)]:
        _, w = land(flight(w, h, n))
    assert w == starts[4, 11]
    assert keyboard(winner) == winner == door((4, 11, 3, 25))[:12140] + v[6758:-100]
    with ThreadPoolExecutor(5) as pool:
        times = list(pool.map(timing, product(range(1, 6), range(23, 28), range(5))))
        seeds = dict(zip(range(235001, 235065), pool.map(seed, range(235001, 235065))))
    Path("detachproof.json").write_text(
        json.dumps({"timing": times, "seeds": seeds}) + "\n"
    )
