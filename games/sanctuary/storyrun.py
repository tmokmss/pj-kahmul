import json
import struct
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from profile import build
from tempfile import TemporaryDirectory

from keymap import keyboard
from run import encode, root, rows, run
from select_run import compact
from storysave import folder, generate, route


def adjust(b):
    v = bytearray(b)
    for i in range(1, len(v), 2):
        if v[i] & 3 in (1, 2):
            v[i] ^= 3
    return bytes(v)


def menu(b):
    return b.replace(encode(". d r jo sb29"), encode(". d . d . d l jo sb29")).replace(
        encode(". d r jo sb50"), encode(". d . d . d l jo sb50")
    )


def replay(b, save):
    with TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        (p / "data").symlink_to(root.parent)
        (p / "user").mkdir()
        (p / "user/Profile.dat").write_bytes(save)
        return list(rows(run(b, base=p / "data")))


def strict(b, a):
    v = bytearray()
    for i in range(len(a) - 1):
        x, y = b[2 * i : 2 * i + 2]
        if y & 3 and a[i][11] != a[i + 1][11]:
            v.extend([x | 32, y | 16])
            v.extend(encode(". " + ("r" if y & 1 else "l")))
            if not x & 32:
                held = x & b[2 * i + 2] & 192
                v.extend([held, held | 8])
        else:
            v.extend([x, y])
    return menu(bytes(v))


def balcony(save):
    b = bytearray(save)
    struct.pack_into("<I", b, 8, 70)
    struct.pack_into("<II", b, 16, 79 * 8192, 73 * 8192)
    b[540 + 431 // 8] &= ~(1 << (431 % 8))
    return b


def from_door(save):
    keys = encode(".10 d .89 rjo r .4 r8 . r5 . l13 .6 d . " + ". jo " * 96)
    assert keyboard(keys) == keys
    Path("storydoor.txt").write_text(compact(keys))
    doors = {}
    for label, b, opened in [
        ("G", build("G"), False),
        ("story", save, True),
        ("G_plus_1393", build("G"), True),
        ("story_minus_1393", save, False),
    ]:
        outside = balcony(b)
        if label == "G_plus_1393":
            outside[540 + 1393 // 8] |= 1 << (1393 % 8)
        if label == "story_minus_1393":
            outside[540 + 1393 // 8] &= ~(1 << (1393 % 8))
        t = replay(keys[:200], outside)
        assert (t[-1][1] == 79) == opened
        doors[label] = [t[15][-1].split(" |")[0], t[-1][1]]
    with TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        (p / "data").symlink_to(root.parent)
        (p / "user").mkdir()
        f = p / "user/Profile.dat"
        f.write_bytes(balcony(save))
        out = run(keys, base=p / "data")
        (folder / "door.trace").write_text(out)
        saved = f.read_bytes()
        assert len(saved) == 1553 and saved[:1540] == save
        (folder / "door.dat").write_bytes(saved)
        return saved, doors


def counted(a):
    return [
        r[1:21] + [r[21] & ~16] + r[22:]
        for i, r in enumerate(a)
        if i and r[2] != a[i - 1][2]
    ]


if __name__ == "__main__":
    cases = [
        ("exitjump", 5998),
        ("ledgeexit", 5941),
        ("centerhold", 5939),
        ("centerxp", 5938),
        ("firstcoast", 5918),
    ]
    save, info = generate()
    assert save == (folder / "Profile.dat").read_bytes()
    saved, doors = from_door(save)
    result = {"door": doors, "profile_sha256": info["sha256"]}
    for name, tick in cases:
        b = encode(Path(name + ".txt").read_text())
        a = replay(b, build("G"))
        assert a[-1][2] == tick
        variants = {
            "original": b,
            "cursor_only": menu(b),
            "swap_only": adjust(b),
            "extra_menus": strict(b, a),
            "both": menu(adjust(b)),
        }
        data = {}
        for label, v in variants.items():
            assert keyboard(v) == v
            t = replay(v, saved)
            data[label] = {
                "updates": t[-1][0],
                "stage": t[-1][1],
                "tick": t[-1][2],
                "hp": t[-1][7],
            }
            if label == "both":
                assert t[-1][1] == 91 and counted(t) == counted(a)
                assert adjust(v) == menu(b)
                Path(f"story{tick}.txt").write_text(compact(v))
                data[label]["weapon_keys"] = sum(bool(x & 3) for x in b[1::2])
                data[label]["booster_menus"] = (len(v) - len(b)) // 8
                data[label]["matched_ticks"] = len(counted(t))
                assert t == replay(v, save)
            else:
                first = next(
                    (
                        i
                        for i, (x, y) in enumerate(zip(counted(a), counted(t)), 1)
                        if x != y
                    ),
                    None,
                )
                data[label]["first_difference"] = first
        leveled = bytearray(saved)
        for slot in range(3):
            struct.pack_into("<I", leveled, 60 + slot * 20, 3)
        late, li = generate(
            route.replace(
                "Cent:370/0162,371,375,450/0015",
                "ArmsItem:6015 Cent:370/0162,371,375,450",
            )
        )
        before, after = variants["both"].split(encode(".6 d . l .14 e"))
        late_keys = (
            before.replace(encode(". d . d . d l jo"), encode(". d . d . d l . l jo"))
            + encode(".6 d . d . d l .10 e")
            + after
        )
        with_map, mi = generate(route.replace("Mimi:308", "Mimi:308,200"))
        with_bubbler, bi = generate(
            route.replace("Weed:600,130", "Weed:202,600,130 Comu:301")
        )
        for label, other, details, v in [
            ("late_pot", late, li, variants["both"]),
            ("late_pot_cursor", late, li, late_keys),
            ("level3", leveled, info, variants["both"]),
            ("map", with_map, mi, variants["both"]),
            (
                "map_cursor",
                with_map,
                mi,
                variants["both"].replace(
                    encode(".6 d . l .14 e"), encode(".6 d . d .14 e")
                ),
            ),
            ("bubbler", with_bubbler, bi, variants["both"]),
        ]:
            assert keyboard(v) == v
            t = replay(v, other)
            data[label] = {
                "items": details["items"],
                "weapons": details["weapons"],
                "stage": t[-1][1],
                "tick": t[-1][2],
                "hp": t[-1][7],
            }
        for label in ("level3", "map_cursor", "late_pot_cursor"):
            assert data[label]["stage"] == 91 and data[label]["tick"] == tick
        result[name] = data
        print(name, data["both"])
    Path("storycheck.json").write_text(json.dumps(result, indent=2) + "\n")

    inputs = [encode(Path(name + ".txt").read_text()) for name, _ in cases]

    def compare(seed):
        outcomes = []
        for source in inputs:
            pair = []
            for keys, profile in [(source, build("G")), (menu(adjust(source)), saved)]:
                with TemporaryDirectory(dir=".local") as tmp:
                    p = Path(tmp).resolve()
                    (p / "data").symlink_to(root.parent)
                    (p / "user").mkdir()
                    (p / "user/Profile.dat").write_bytes(profile)
                    r = next(rows(run(keys, False, seed=seed, base=p / "data")))
                    pair.append(r[1:19])
            outcomes.append(pair)
        return outcomes

    seeds = range(261001, 261065)
    with ThreadPoolExecutor(4) as pool:
        results = dict(zip(seeds, pool.map(compare, seeds)))
    Path("storyseeds5918.json").write_text(
        json.dumps({"cases": cases, "order": ["G", "story"], "seeds": results}) + "\n"
    )
