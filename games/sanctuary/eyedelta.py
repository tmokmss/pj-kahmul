import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from pulseverify import adjust, counted, encode, folder, menu, replay, rows, run, winner

inputs = [winner] + [encode(Path(f"eyesave{d}.txt").read_text()) for d in (20, 24)]


def compare(seed):
    return [next(rows(run(z, False, seed=seed)))[1:15] for z in inputs]


def detail(z):
    a = list(rows(run(z)))
    t = replay(menu(adjust(z)), (folder / "door.dat").read_bytes())
    assert counted(t) == counted(a)
    i = next(i for i, r in enumerate(a) if r[1] == 87 and r[16] == 222)
    final = next(i for i, r in enumerate(a) if r[1] == 87 and r[16] == 421)
    return {
        "hp": [r[15] for r in a[i - 1 : i + 4]],
        "xp": [r[:15] for r in a if 5045 <= r[2] <= 5054],
        "ammo": a[final - 1][:17],
        "last": a[-1][:17],
        "story": t[-1][:17],
    }


if __name__ == "__main__":
    result = list(map(detail, inputs))
    with ThreadPoolExecutor(2) as pool:
        seeds = range(291001, 291065)
        out = dict(zip(seeds, pool.map(compare, seeds)))
    print(
        [(r["hp"], r["ammo"][14], r["last"][2], r["story"][0]) for r in result],
        {r[0] for group in out.values() for r in group},
    )
    Path("eyedelta.json").write_text(json.dumps({"cases": result, "seeds": out}) + "\n")
