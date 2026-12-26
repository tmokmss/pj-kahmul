import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesaband import adjust, offset
from run import rows, run
from select_run import compact

src = adjust((5, 10, 6, 258039))


def aim(q, route=src, advance=6):
    k, d = q
    z = bytearray(route)
    i = 2 * (k + offset - advance)
    z[i] = (z[i] & 115) | d
    z[i + 1] = (z[i + 1] & 127) | (d & 128)
    assert keyboard(z) == z
    return bytes(z)


def test(q, route, advance):
    z = aim(q, route, advance)
    r = next(rows(run(z[: 2 * (10975 + offset - advance)], False)))
    if r[16] == 501:
        a = next(rows(run(z, False)))
        return [-a[1], a[2], q, r[:17], a[:18]]
    return [0, r[15], q, r[:17], []]


def search(route, advance, name):
    jobs = [
        (k, d)
        for k, d in product(range(10325, 10559), [0, 128, 132, 136])
        if route[2 * (k + offset - advance)] & 140 != d
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(lambda q: test(q, route, advance), jobs))
    print(len(out), sum(r[0] < 0 for r in out), sum(r[0] == -91 for r in out), out[:1])
    Path(name + "-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path(name + ".txt").write_text(compact(aim(out[0][2], route, advance)))


if __name__ == "__main__":
    search(src, 6, "mesapress")
