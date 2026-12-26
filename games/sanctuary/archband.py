import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from archwindow import new
from keymap import keyboard
from run import rows, run


def approaches():
    states = {(475903, 0): 0}
    for i in range(9390, 9415):
        layer = {}
        for (x, v), mask in states.items():
            for left in (0, 1):
                if i <= 9405:
                    speed = v + 34 if left else max(0, v - 51)
                else:
                    speed = v + 32 * left
                pos = x - (speed if speed > 51 else 0)
                if pos >= 403900 + 44 * 1535:
                    layer.setdefault((pos, speed), 2 * mask + left)
        states = layer
    found = {}
    for (x, _), mask in states.items():
        pos = x - 44 * 1535
        if 403900 <= pos <= 404010:
            found.setdefault(pos, mask)
    return sorted(found.items())


def test(pair):
    target, mask = pair
    z = bytearray(new)
    for i in range(9390, 9415):
        z[2 * i] = (z[2 * i] & 254) | ((mask >> (9414 - i)) & 1)
    assert keyboard(z) == z
    a = list(rows(run(z[:19440]).split("@ 9458 ", 1)[1]))
    r = a[0]
    assert r[0] == 9459 and r[3] == target, (target, r[:10])
    wall = next(t for t in a if t[0] == 9699)
    end = next(rows(run(z, False)))
    return [target, mask, r[-1].split("|")[0], wall[:10], end[:15]]


if __name__ == "__main__":
    with ThreadPoolExecutor(3) as pool:
        out = list(pool.map(test, approaches()))
    Path("archband.json").write_text(json.dumps(out) + "\n")
    for xs in [
        [x for x, m, s, r, e in out if f(s, r, e)]
        for f in (
            lambda s, r, e: True,
            lambda s, r, e: s.startswith("Running"),
            lambda s, r, e: r[5] == -1535,
            lambda s, r, e: e[1] == 91,
        )
    ]:
        print(len(xs), xs[:3], xs[-3:])
