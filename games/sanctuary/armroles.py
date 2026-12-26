import json
import os
import re
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from storyrun import adjust, generate, menu, replay, route

b = encode(Path("curvejoin.txt").read_text())


def summary(a):
    bombs = {}
    for r in a:
        if r[1] != 82:
            continue
        for x in re.findall(r"\|322,(\d+),\d+,\d+,2\b", r[-1]):
            bombs.setdefault(x, r[2])
    return {
        "bombs": bombs,
        "end": a[-1][:15],
        "press": next((r[2] for r in a if r[1] == 82 and r[16] == 501), None),
    }


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    a = list(rows(run(b)))
    results = {"original": summary(a)}
    for weapon, start, end in [
        (10, 1700, 1800),
        (1, 1810, 1910),
        (1, 2050, 2150),
        (12, 2350, 2550),
        (10, 2570, 2600),
        (10, 2640, 2670),
        (10, 2980, 3030),
        (10, 3380, 3512),
        (10, 4100, 4210),
        (10, 4720, 4797),
        (10, 5047, 5236),
        (10, 5870, 5910),
    ]:
        v = bytearray(b)
        count = 0
        for i, r in enumerate(a[:-1]):
            if (
                r[11] == weapon
                and start <= r[2] < end
                and a[i + 1][2] != r[2]
                and v[2 * i] & 128
            ):
                v[2 * i] &= 127
                v[2 * i + 1] &= 127
                count += 1
        assert count and keyboard(v) == v
        data = summary(list(rows(run(v))))
        data["shots_held_updates"] = count
        results[f"{weapon}:{start}-{end}"] = data
    for label, events in [
        ("story", route),
        ("blade", route.replace("Little:200 ", "")),
    ]:
        save, info = generate(events)
        data = summary(replay(menu(adjust(b)), save))
        data["weapons"] = info["weapons"]
        results[label] = data
    current = encode(Path("delayrise.txt").read_text())
    assert current[2 * 619 :] == b[2 * 621 :]
    for label, events in [
        ("latest", route),
        ("latest_blade", route.replace("Little:200 ", "")),
    ]:
        save, info = generate(events)
        a = replay(menu(adjust(current)), save)
        data = summary(a)
        data["weapons"] = info["weapons"]
        results[label] = data
    for k, d in results.items():
        print(k, d["bombs"], d["press"], d["end"][:3], d["end"][7])
    Path("armroles.json").write_text(json.dumps(results, indent=2) + "\n")
