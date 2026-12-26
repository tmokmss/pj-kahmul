import json
from itertools import product
from pathlib import Path

from storyrun import adjust, encode, generate, menu, replay, route

if __name__ == "__main__":
    keys = menu(adjust(encode(Path("delayrise.txt").read_text())))
    chests = [
        "Weed:302 Head:31",
        "WeedB:300 Head:31",
        "Eggs2:320 Head:32",
        "EggR2:304,1000,302 Head:32",
    ]
    out = []
    for picked in product([False, True], repeat=4):
        events = route
        for chest, keep in zip(chests, picked):
            if not keep:
                assert events.count(chest) == 1
                events = events.replace(chest, "")
        save, info = generate(events)
        ammo = info["ammo"][1]
        assert ammo == 10 + 5 * sum(picked)
        a = replay(keys + encode(".300"), save)
        a = a[: next((r[0] + 1 for r in a if r[1] == 91), len(a))]
        final = next((r for r in a if r[1] == 87 and r[16] == 421), None)
        empty = next((r[2] for r in a if r[11] == 10 and r[14] == 0), None)
        out.append([picked, ammo, final[:17] if final else None, empty, a[-1][:17]])
        print(ammo, final[11:15] if final else None, empty, a[-1][1:3], a[-1][7])
    Path("armammo.json").write_text(
        json.dumps({"chests": chests, "results": out}) + "\n"
    )
