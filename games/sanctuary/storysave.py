import hashlib
import json
import re
import struct
from pathlib import Path
from profile import build

from data import root, script

# Selected event branches, not a playthrough. A slash stops at a taken jump.
route = """
Start:200 Pole:200 Cave:103,400 Mimi:302 Pool:300 Mimi:308 Barr:1000,1001
Mimi:101 Plant:400 Cemet:300 Pens1:200 Eggs:500,400 EggR:300 Head:30
Eggs:401 Egg6:200 Egg1:201 Eggs:503,600 EggX:200 Eggs:102 Pens2:700 Mimi:400,420
Pens1:620 Mimi:600 Weed:98,200,500,503 Santa:500 Weed:302 Head:31
Chako:201 Weed:202 Chako:202,90 Weed:230,234,233,105 Malco:200,204,203,302,304
Weed:236,110 Frog:200,1000 Weed:202 Santa:301 Weed:202 Malco:312
WeedB:300 Head:31 WeedD:304 Weed:305,250 Shelt:200 Weed:600,130
Pens1:625 SandE:600 Curly:300,400,410 CurlyS:401 Jenka1:201
Sand:500,401 Jenka1:201/0590,220 Sand:402 Jenka1:201/0591,221
Dark:400 Jenka1:201/0592,222 Sand:501,412 Jenka2:200,220
Gard:502,503,600,601,100 MazeI:300,402 MazeA:401 MazeO:300,400,320
MazeW:104 MazeD:200,300 MazeO:302,322,101 MazeW:1000 MazeB:500
MazeS:300,321,600,201 MazeM:330,111 Drain:150
Almond:200,340,202,351,210,240,452,1000,1100,1110,307
River:110 Pixel:251,202,222,253,254,256 Stream:1001,1002,1003 Pens1:651 ArmsItem:6023
Eggs2:320 Head:32 EggR2:304,1000,302 Head:32 EggX2:500/0501,501
Little:210 Clock:201 Itoh:200,400,401 Cent:260,266,136 CentW:150
Jail1:220,200 ArmsItem:6026 Cent:320,311 CentW:152 Cemet:201 Mapi:402,410 ArmsItem:6033
Mapi:420,500 Oside:131 Little:200 Cent:320,322,324,500 Momo:200,203,205,207
Cent:252,416 Lounge:202 Momo:210 Itoh:403 Momo:211,281
Cent:370/0162,371,375,450/0015 ArmsItem:6023 Ring1:502 Ring2:502,410,420 Ring3:502,1000,1001,1002,1010 Blcny2:300 Ring3:600
Blcny2:310,121 Head:16
"""
folder = Path(".local/story")


def generate(events=route):
    items = []
    weapons = []
    ammo = {}
    flags = set()
    slots = {}
    hp = 3
    equip = 0
    history = []
    for block in events.split():
        name, ids = block.split(":")
        path = (root.parent if name in ("Head", "ArmsItem") else root) / (name + ".tsc")
        scripts = {e[:4]: e[4:] for e in script(path).split("#")[1:]}
        for event in ids.split(","):
            no, _, stop = event.partition("/")
            s = scripts[no.zfill(4)]
            if stop:
                branch = re.search(r"<(FLJ|ITJ|YNJ)" + stop, s)
                assert branch, (name, event)
                if branch[1] == "FLJ":
                    assert int(stop) in flags
                if branch[1] == "ITJ":
                    assert int(stop) in items
                s = s[: branch.start()]
            if name == "Head" and no in ("30", "31", "32"):
                assert no == ("32" if 202 in flags else "31" if 201 in flags else "30")
            if (name, no) == ("Clock", "201"):
                assert 1042 in flags
            if (name, no) == ("Cemet", "201"):
                assert 1371 in flags
            if (name, no) == ("Little", "200"):
                assert 1370 in flags
            if (name, no) == ("MazeS", "201"):
                assert 201 in flags
            if (name, no) == ("Cent", "450"):
                assert 1039 in flags and (15 in items) == bool(stop)
            if (name, no) == ("Ring3", "1002"):
                assert 23 in items and 1046 in flags
            if (name, no) == ("Blcny2", "121"):
                assert 1393 in flags
            if "<DNP" in s:
                for _, _, flag, event_id, kind, _ in struct.iter_unpack(
                    "<6H", path.with_suffix(".pxe").read_bytes()[8:]
                ):
                    if (
                        kind == 32 or flag in (1250, 1340, 391, 834, 1560, 560)
                    ) and f"<DNP{event_id:04}" in s:
                        flags.add(flag)
            ops = re.findall(
                r"<(IT[+-]|AM[+-]|TAM|FL[+-]|ML\+|EQ[+-]|PS\+)(\d{4}(?::\d{4})*)", s
            )
            for op, args in ops:
                x, *v = map(int, args.split(":"))
                if op == "IT+" and x not in items:
                    items.append(x)
                if op == "IT-" and x in items:
                    items.remove(x)
                if op == "FL+":
                    flags.add(x)
                if op == "FL-":
                    flags.discard(x)
                if op == "EQ+":
                    equip |= x
                if op == "EQ-":
                    equip &= ~x
                if op == "ML+":
                    hp += x
                if op == "PS+":
                    slots[x] = v[0]
                if op == "AM+":
                    if x not in weapons:
                        weapons.append(x)
                    ammo[x] = ammo.get(x, 0) + v[0]
                if op == "AM-":
                    weapons.remove(x)
                if op == "TAM":
                    weapons[weapons.index(x)] = v[0]
                    ammo[v[0]] = v[1] or ammo[x]
            if any(op.startswith(("IT", "AM", "TAM")) for op, _ in ops):
                history.append([name, no, items.copy(), weapons.copy()])
    if events == route:
        assert hp == 50 and equip == 52
        assert weapons == [1, 10, 12] and ammo[10] == 30
        assert items == [4, 1, 7, 9, 10, 15, 17, 19, 30, 21, 22, 25, 26, 33, 39, 23]
    old = build("G")
    oldflags = {i for i in range(8000) if old[540 + i // 8] & (1 << (i % 8))}
    b = old[:56] + bytearray(1484)
    struct.pack_into("<3H", b, 28, hp, 0, hp)
    struct.pack_into("<I", b, 44, equip)
    for i, w in enumerate(weapons):
        struct.pack_into("<5I", b, 56 + i * 20, w, 1, 0, ammo[w], ammo[w])
    struct.pack_into(f"<{len(items)}I", b, 216, *items)
    for i, pair in enumerate(slots.items()):
        struct.pack_into("<2I", b, 344 + i * 8, *pair)
    b[536:540] = b"FLAG"
    for f in flags:
        b[540 + f // 8] |= 1 << (f % 8)
    info = {
        "items": items,
        "weapons": weapons,
        "ammo": [ammo[w] for w in weapons],
        "hp": hp,
        "equip": equip,
        "slots": slots,
        "flags": sorted(flags),
        "added": sorted(flags - oldflags),
        "removed": sorted(oldflags - flags),
        "history": history,
        "sha256": hashlib.sha256(b).hexdigest(),
    }
    return b, info


if __name__ == "__main__":
    b, info = generate()
    print({k: v for k, v in info.items() if k not in ("flags", "added", "history")})
    folder.mkdir(exist_ok=True)
    (folder / "Profile.dat").write_bytes(b)
    Path("storysave.json").write_text(json.dumps(info, indent=2) + "\n")
