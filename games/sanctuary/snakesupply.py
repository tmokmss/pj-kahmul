import os
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from select_run import compact

base = encode(Path("keyboard.txt").read_text())


def supply(c):
    t, k = c
    v = bytearray(base)
    for i, z in [
        (614, 0),
        (651, 2),
        (655, 1),
        (700, 2),
        (708, 1),
        (853, 1),
        (855, 2),
        (901, 1),
        (903, 2),
        (944, 2),
        (947, 1),
        (997, 1),
        (999, 2),
        (1014, 1),
        (1017, 2),
        (1059, 0),
    ]:
        v[2 * i + 1] = z
    v[2 * t + 1] = k
    v[2 * 3212 + 1] = 3 - k
    return bytearray(keyboard(v))


def kit(c):
    t, k, period, phase, offset = c
    v = supply((t, k))
    for i in range(1504, 2701):
        if not period or (i + phase) % period:
            v[2 * i] &= 127
            v[2 * i + 1] &= 127
    if offset:
        for i in range(1604, 1656):
            v[2 * i] &= 191
            v[2 * i + 1] &= 191
        for i in [1604 + offset, *range(1606 + offset, 1656 + offset)]:
            v[2 * i] |= 64
            v[2 * i + 1] |= 64
    return bytearray(keyboard(v))


def test(c):
    v = kit(c)
    r = next(rows(run(v[:6354], False)))
    if r[1] == 82:
        return -r[7], r[11:15], c


def split(t):
    v = bytearray(base)
    v[t * 2 + 1] = 1
    for i, z in [
        (853, 1),
        (855, 2),
        (901, 1),
        (903, 2),
        (944, 2),
        (947, 1),
        (997, 1),
        (999, 2),
        (1014, 1),
        (1017, 2),
        (1059, 0),
    ]:
        if i > t:
            v[2 * i + 1] = z
    return bytearray(keyboard(v))


def divert(c):
    t, a, b, k = c
    v = split(t)
    v[2 * a + 1] |= k
    v[2 * b + 1] |= 3 - k
    return v


def assess(c):
    r = next(rows(run(divert(c)[:6450], False)))
    if r[1] == 82:
        return -r[7], r[11:15], c


def burst(c):
    t, k, a, b, f, n = c
    v = divert((t, a, b, k))
    for i in range(f, f + n):
        v[i * 2] &= 127
        v[i * 2 + 1] &= 127
    return v


def check(c):
    v = burst(c)
    r = next(rows(run(v[:6450], False)))
    if r[1] == 82 and r[11:13] == [1, 2]:
        m = next(rows(run(v[:6872], False)))
        if m[11:13] == [10, 2]:
            return -r[7], -m[14], c


def observe(v, seed):
    assert keyboard(v) == v
    seen = {}
    weapons = {}
    for r in rows(run(v, seed=seed)):
        if r[0] in (1100, 1628, 1756, 3177, 3225, 3436, 3850):
            weapons[r[0]] = r[:15]
        if 3200 < r[0] < 4300 and r[1] == 82:
            for n in r[-1].split("|"):
                if n.startswith("322,"):
                    _, x, _y, _h, a = map(int, n.split(",")[:5])
                    if a == 2:
                        seen.setdefault(x, r[2])
    return {"bombs": seen, "states": weapons, "end": r[:9]}


if __name__ == "__main__":
    import json
    from concurrent.futures import ThreadPoolExecutor
    from itertools import product

    cases = list(
        product(
            [1100, 1541, 1565, 1599, 1620, 1640, 1670],
            (1, 2),
            (0, 2, 4, 6, 8, 10, 12, 16),
            range(0, 6, 2),
            (-3, -2, -1, 0, 1, 2),
        )
    )
    cases = sorted({(t, k, p, f % p if p else 0, d) for t, k, p, f, d in cases})
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3])

    pairs = list(
        product([850, 890], range(1550, 1628, 3), range(1757, 1850, 4), [1, 2])
    )
    with ThreadPoolExecutor(6) as pool:
        both = sorted(filter(None, pool.map(assess, pairs)))
    print(len(pairs), len(both), both[:3])

    trials = list(
        product(
            [850, 890],
            [1, 2],
            [1550, 1625],
            [1757, 1835, 1850],
            range(1510, 1800, 10),
            [10, 30, 80, 180],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        success = sorted(filter(None, pool.map(check, trials)))
    print(len(trials), len(success), success[:2])
    os.environ["HAZARDS"] = "1"
    paths = {"control": base, "snake": kit(out[0][2]), "split": burst(success[0][2])}
    Path("splitxp.txt").write_text(compact(paths["split"]))
    assert encode(Path("splitxp.txt").read_text()) == paths["split"]
    results = {}
    for seed in [12345, *range(220001, 220033)]:
        results[seed] = {k: observe(v, seed) for k, v in paths.items()}
    Path("snakesupply.json").write_text(
        json.dumps(
            {
                "counts": [len(cases), len(pairs), len(trials)],
                "snake": out,
                "divert": both,
                "split": success,
                "replay": results,
            }
        )
        + "\n"
    )
