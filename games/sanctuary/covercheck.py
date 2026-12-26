import os

from driftpass import to_press
from landcover import cover
from landgain import gain
from landmatch import match
from ordercheck import (
    Path,
    ThreadPoolExecutor,
    adjust,
    carry,
    counted,
    encode,
    folder,
    json,
    keyboard,
    menu,
    product,
    replay,
    rows,
    run,
)

best = encode(Path("landend.txt").read_text())
new = encode(Path("coverend.txt").read_text())


def compare(s):
    fixed = [next(rows(run(v, False, seed=s)))[:17] for v in [best, new]]
    r = carry(s)
    state = r[4][0]
    result = [s, fixed, state]
    if state[1] != 82 or not r[4][2]:
        return result
    v = to_press(r)[: 2 * state[0]]
    for z in [best, new]:
        w = v + z[2 * 8307 :]
        assert keyboard(w) == w
        a = list(rows(run(w, seed=s)))
        assert a[state[0]][:15] == state
        result.append(
            [
                next((p[:17] for p in a if p[1] == 82 and p[3] <= 420 * 512), None),
                next((p[:17] for p in a if p[1] == 82 and p[16] == 101), None),
                a[-1][:17],
            ]
        )
    return result


def nearby(q):
    t, n, i = q
    w = bytearray(cover((i, 2, 2, 128))[: 2 * 13282] + best[2 * 13319 :])
    w[: 2 * 11153] = gain(((1, 9185, 21, 2), t, 9361))[: 2 * 11153]
    w[2 * 11267 : 2 * 11320] = match((0, 11267, n))[2 * 11267 : 2 * 11320]
    assert keyboard(w) == w
    if q == (9350, 46, 12388):
        assert w == new
    return [q, next(rows(run(w + bytes(160), False)))[:17]]


def hall():
    old = encode(Path("volleyfinish.txt").read_text())
    out = []
    for k in range(5):
        v = bytearray(old if k < 3 else new)
        if k < 3:
            for i in [14359, 15938][:k]:
                v[2 * i] &= 127
                v[2 * i + 1] &= 127
            marks = [14360, 15939, 15943, 16033]
        else:
            if k == 4:
                for i in range(14317, 14320):
                    v[2 * i + 1] &= 252
            marks = [14319, 15898, 15902, 15992]
        assert keyboard(v) == v
        a = list(rows(run(v)))
        hp = int(a[marks[-1]][-1].split(" |340,")[1].split(",")[2])
        assert hp == (152 if k == 1 else 0)
        out.append(
            {
                "shots": [a[i][:17] for i in marks[:3]],
                "first_form": [marks[-1], hp],
                "end": a[-1][:17],
            }
        )
    return out


if __name__ == "__main__":
    a = list(rows(run(new)))
    b = replay(menu(adjust(new)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5773]
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        window = list(
            pool.map(
                nearby, product(range(9348, 9353), range(44, 49), range(12386, 12391))
            )
        )
        seeds = list(pool.map(compare, range(371001, 371065)))
    Path("covercheck.json").write_text(
        json.dumps(
            {"window": window, "seeds": seeds, "hall": hall(), "story": b[-1][:17]},
            separators=(",", ":"),
        )
        + "\n"
    )
