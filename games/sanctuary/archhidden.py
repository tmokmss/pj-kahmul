import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archwindow import new
from keymap import keyboard
from run import rows, run


def route(mask, skip):
    z = bytearray(new)
    for i in range(9390, 9415):
        z[2 * i] = (z[2 * i] & 254) | ((mask >> (9414 - i)) & 1)
    if skip:
        z[2 * skip] &= 127
        z[2 * skip + 1] &= 127
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = route(*q)
    a = list(rows(run(z[:20400]).split("@ 9458 ", 1)[1]))
    xp = next(r[13] for r in a if r[0] == 9718)
    trigger = next((r[2] for r in a if "|322,336,184,968,2" in r[-1]), None)
    return [q, a[0][:20], xp, trigger, next(rows(run(z, False)))[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    group = [
        m
        for x, m, *_ in json.loads(Path("archhistory.json").read_text())
        if x == 403959
    ][:2]
    u, v = [route(m, 0) for m in group]
    assert u == new and u[9415 * 2 :] == v[9415 * 2 :]
    a, b = [list(rows(run(z))) for z in (u, v)]
    diff = [(r, t) for r, t in zip(a, b) if r != t]
    first = next((r, t) for r, t in diff if r[0] >= 9459)
    last = max(r[0] for r, t in diff if r[0] < 9459)
    print(last, first[0][0], [i for i, (x, y) in enumerate(zip(*first)) if x != y])
    shots = [0] + [k for k in range(9360, 9460) if u[2 * k] & 128 and not u[2 * k] & 32]
    with ThreadPoolExecutor(3) as pool:
        data = list(pool.map(test, product(group, shots)))
    print(len(data), [(q, xp, t, e[2]) for q, r, xp, t, e in data if e[1] == 91])
    Path("archhidden.json").write_text(
        json.dumps({"last": last, "first": first, "data": data}) + "\n"
    )
