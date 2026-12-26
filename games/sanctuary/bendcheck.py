import struct

from bendpass import best, record, route
from data import root
from lipverify import (
    Path,
    ThreadPoolExecutor,
    adjust,
    counted,
    folder,
    json,
    menu,
    product,
    replay,
    rows,
    run,
)


def compare(seed):
    out = []
    for v in (record, best):
        a = list(rows(run(v, seed=seed)))
        out.append([next((p[:15] for p in a if p[1] == 81), None), a[-1][:17]])
    return [seed, out]


def test(q):
    v = route(q)
    a = list(rows(run(v[: 2 * 1547])))
    if len(a) <= 1335:
        return [q, a[-1][:15]]
    p = a[-1]
    end = next(rows(run(v, False)))[:17] if p[7] and p[13] == 41 else None
    return [q, p[:15], a[1068][:15], a[1069][:15], a[1335][:15], end]


if __name__ == "__main__":
    assert route((801, 801, 1041, 1070)) == record
    tbl = (root.parent / "npc.tbl").read_bytes()
    i = len(tbl) // 24 * 16 + 4 * 27
    bounds = list(tbl[i : i + 4])
    npc = next(
        r
        for r in struct.iter_unpack("<6H", (root / "Hell1.pxe").read_bytes()[8:])
        if r[:2] == (5, 38)
    )
    assert npc[4] == 27 and bounds == [8, 8, 24, 8]
    a = list(rows(run(best)))
    b = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5763]
    controls = [test(q) for q in product([801], [801, 812], [1041, 1068], [1069, 1070])]
    jobs = list(product(range(801, 806), range(810, 815), range(1065, 1070), [1069]))
    with ThreadPoolExecutor(4) as pool:
        window = list(pool.map(test, jobs))
        seeds = list(pool.map(compare, range(377001, 377065)))
    print(b[-1][:15], [(q, p[1:3]) for q, *_, p in window if p and p[1] == 91])
    Path("bendcheck.json").write_text(
        json.dumps(
            {
                "npc": npc,
                "bounds": bounds,
                "story": b[-1][:17],
                "controls": controls,
                "window": window,
                "seeds": seeds,
            }
        )
        + "\n"
    )
