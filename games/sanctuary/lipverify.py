from lipcheck import (
    Path,
    ThreadPoolExecutor,
    adjust,
    counted,
    encode,
    folder,
    json,
    menu,
    os,
    replay,
    rows,
    run,
    winner,
)
from lipcorner import base, corner, curve
from select_run import compact
from shaftlip import keyboard, product

record = corner((789, 792, 792, 797, 2))


def control(mask):
    v = bytearray(winner)
    for j, (i, t) in enumerate(((778, 780), (796, 798), (798, 800), (1435, 1467))):
        if mask & (1 << j):
            v[2 * i : 2 * t] = record[2 * i : 2 * t]
    assert keyboard(v) == v
    a = list(rows(run(v)))
    return [
        mask,
        [a[i][:15] for i in [803, 1456, 1548, 3736] if i < len(a)],
        a[-1][:17],
    ]


def nearby(q):
    n, f, t = q
    v = bytearray(curve((1, t, n, 1)))
    v[2 * 796 : 2 * 800] = record[2 * 796 : 2 * 800]
    v[2 * 789 : 2 * 790] = bytes([2, 0])
    v[2 * f] |= 128
    v[2 * f + 1] |= 128
    if q == (8, 789, 1435):
        assert v == record
    assert keyboard(v) == v
    return [q, next(rows(run(v, False)))[:17]]


def compare(s):
    out = []
    for v in (winner, base, record):
        a = list(rows(run(v, seed=s)))
        out.append(
            [
                a[1548][:15] if len(a) > 1548 else None,
                next((p[:15] for p in a if p[1] == 81), None),
                a[-1][:17],
            ]
        )
    return [s, out]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    story = []
    for v, name, ticks in [(base, "lipturn", 5765), (record, "lipfast", 5764)]:
        p = Path(name + ".txt")
        if p.exists():
            assert encode(p.read_text()) == v
        else:
            p.write_text(compact(v))
        a = list(rows(run(v)))
        b = replay(menu(adjust(v)), (folder / "door.dat").read_bytes())
        assert counted(a) == counted(b) and b[-1][1:3] == [91, ticks]
        story.append(b[-1][:17])
    print(story, flush=True)
    controls = [control(m) for m in range(16)]
    print([(m, e[1:3]) for m, _, e in controls], flush=True)
    with ThreadPoolExecutor(4) as pool:
        window = list(
            pool.map(nearby, product(range(6, 11), range(787, 792), range(1433, 1438)))
        )
        seeds = list(pool.map(compare, range(376001, 376065)))
    Path("lipverify.json").write_text(
        json.dumps(
            {"story": story, "controls": controls, "window": window, "seeds": seeds},
            separators=(",", ":"),
        )
        + "\n"
    )
