import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesafront import new, spray
from run import rows, run

initial = spray((8816, 8833, 3))
offset = (len(initial) - len(new)) // 2


def attack(q):
    start, release, fire, aim = q
    z = bytearray(initial)
    for k in range(9076, 9122):
        j = 64 * (k >= start and k != release)
        s = 128 * bool(
            (k % 2 == 0) if not fire or not fire - 4 <= k < fire + 2 else k == fire
        )
        i = 2 * (k + offset)
        z[i : i + 2] = bytes(
            [
                j + s + (aim if k == fire else 1),
                j + s + (k == fire - 4) + 2 * (k == fire + 1),
            ]
        )
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = attack(q)
    r = next(rows(run(z[: 2 * (9126 + offset)], False)))
    return [r[3], q, r[:15]]


if __name__ == "__main__":
    jobs = [
        (a, b, f, d)
        for a, b in product(range(9081, 9097), [0, 9096, 9098, 9100, 9102])
        if not b or b > a
        for f, d in [(0, 1), *product(range(9080, 9097, 2), [1, 9])]
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(x < 1106 * 512 for x, q, r in out), out[:2])
    Path("mesamissile-search.json").write_text(json.dumps(out) + "\n")
