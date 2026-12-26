import os

from dropcheck import (
    Path,
    ThreadPoolExecutor,
    adjust,
    best,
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
    to_press,
)
from dropjoin import join

wall = encode(Path("wallpass.txt").read_text())


def approach(r):
    s = r[0]
    if not r[4][2]:
        return None
    v = to_press(r)
    a = list(rows(run(v, seed=s)))
    hit = next(
        (
            p
            for p in a
            if p[1] == 82
            and p[3] == 381 * 512
            and p[8]
            and p[4] < 172 * 512
            and p[10] & 1
        ),
        None,
    )
    if not hit:
        return None
    k = hit[0]
    w = bytearray(v[: 2 * k] + bytes([1, 0]) * 75)
    b = list(rows(run(w, seed=s)))
    fall = next((p for p in b[k:] if p[4] >= 172 * 512), None)
    if not fall:
        return None
    return v, a, hit, fall, bytes(w[: 2 * fall[0]])


def compare(s):
    fixed = [next(rows(run(v, False, seed=s)))[:17] for v in [best, wall]]
    r = carry(s)
    result = [s, fixed, r[4][0]]
    reached = approach(r)
    if not reached:
        return result
    _, a, hit, fall, start = reached
    k = hit[0]
    w = start + bytes([65, 64]) * 95
    assert keyboard(w) == w
    c = list(rows(run(w, seed=s)))
    result.extend([hit[:12], fall[:12]])
    for trace in [a, c]:
        result.append(
            next((p[:12] for p in trace[k:] if p[3] <= 224 * 512 and p[7] > 0), None)
        )
    return result


def nearby(q):
    v = join(q)
    return [q, next(rows(run(v, False)))[:17] if v else None]


if __name__ == "__main__":
    assert keyboard(wall) == wall == join((13174, 13216, 13229, 13177))[: len(wall)]
    a = list(rows(run(wall)))
    b = replay(menu(adjust(wall)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5777]
    print(b[-1][:17], flush=True)
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        window = list(
            pool.map(
                nearby,
                product(
                    range(13172, 13177),
                    range(13214, 13219),
                    range(13227, 13232),
                    [13177],
                ),
            )
        )
        print(sum(bool(t[-1]) and t[-1][1] == 91 for t in window), flush=True)
        seeds = list(pool.map(compare, range(365001, 365065)))
    print(
        {p[1] for t in seeds for p in t[1]},
        sum(t[2][1] == 82 for t in seeds),
        sum(len(t) == 7 for t in seeds),
    )
    Path("wallcheck.json").write_text(
        json.dumps({"story": b[-1][:17], "window": window, "seeds": seeds}) + "\n"
    )
