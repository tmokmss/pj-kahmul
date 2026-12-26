import json
import os
import re
from pathlib import Path

from storyrun import adjust, encode, generate, keyboard, menu, replay, route

base = encode(Path("mesatwin.txt").read_text())


def profile(main, blade):
    events = route
    if main != 1:
        events = events.replace("MazeA:401 ", "")
    if main == 4:
        events = events.replace("Curly:300,400,410", "Curly:300,400,410,415")
    if main == 13:
        events = events.replace("Eggs2:320", "Pole:301,302 Eggs2:320")
    if blade:
        events = events.replace("Little:200 ", "")
    s, d = generate(events)
    assert d["weapons"] == [main, 10] + ([3] if main != 1 else []) + [
        9 if blade else 12
    ]
    return s, d


def keys(main):
    v = bytearray(adjust(base))
    if main != 1:
        for i in (9149, 9203, 9219, 9272, 9746, 9814):
            assert v[2 * i + 1] & 3
            v[2 * (i - 2) + 1] |= v[2 * i + 1] & 3
    return menu(bytes(v))


def detail(a):
    bombs = {}
    for r in a:
        for x in re.findall(r"\|322,(\d+),\d+,\d+,2\b", r[-1]):
            bombs.setdefault(x, r[2])
    return {
        "entry": next((r[:15] for r in a if r[1] == 82), None),
        "bombs": bombs,
        "end": a[-1][:15],
    }


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    out = {}
    for main in (1, 13, 4, 2):
        v = keys(main)
        assert keyboard(v) == v
        for blade in (False, True):
            s, d = profile(main, blade)
            r = detail(replay(v, s))
            print(d["weapons"], r["entry"], r["bombs"], r["end"][:3])
            out[str(d["weapons"])] = r
    Path("weaponroutes.json").write_text(json.dumps(out, indent=2) + "\n")
