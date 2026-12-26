import os

from wallcheck import adjust, approach, carry, counted, encode, folder, menu, replay
from wallwalk import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    rows,
    run,
    swap,
    walk,
    wall,
)

new = encode(Path("wallend.txt").read_text())


def compare(s):
    fixed = [next(rows(run(v, False, seed=s)))[:17] for v in (wall, new)]
    r = carry(s)
    result = [s, fixed, r[4][0]]
    reached = approach(r)
    if not reached:
        return result
    _, _, hit, fall, start = reached
    v = (
        start
        + bytes([65, 64]) * (fall[8] - 2)
        + wall[2 * 12438 : 2 * 12657]
        + bytes([1, 0]) * 120
    )
    a = list(rows(run(v, seed=s)))
    p = next((t for t in a[hit[0] :] if t[16] == 101), None)
    if not p:
        return result
    result.append(p[:17])
    for z in (wall, new):
        w = v[: 2 * p[0]] + z[2 * 12689 :]
        assert keyboard(w) == w
        b = list(rows(run(w, seed=s)))
        result.append(
            [
                next((t[:17] for t in b[p[0] :] if t[16] == 501), None),
                next((t[:17] for t in b[p[0] :] if t[1] == 85), None),
                b[-1][:17],
            ]
        )
    return result


def nearby(q):
    i, j, a, b, c = q
    v = wall if i == j else swap((i, j))
    if v is None:
        return [q, None, None]
    w = v[: 2 * 13164] + walk((a, b, c))[2 * 13164 :]
    r = list(rows(run(w[: 2 * 13340])))
    p = next((t[:17] for t in r[12990:] if t[16] == 501), None)
    k = next((t[0] for t in r if t[1] == 85), None)
    if not k:
        return [q, p, None]
    z = w[: 2 * k] + wall[2 * 13320 :]
    assert keyboard(z) == z
    return [q, p, next(rows(run(z, False)))[:17]]


if __name__ == "__main__":
    keys = (13170, 13209, 13231)
    assert keyboard(new) == new == walk(keys)[: 2 * 13319] + wall[2 * 13320 :]
    a = list(rows(run(new)))
    b = replay(menu(adjust(new)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5776]
    print(b[-1][:17], flush=True)
    os.environ["HAZARDS"] = "1"
    controls = [
        nearby((*q, *w))
        for q, w in product(
            [(12825, 12825), (12825, 12829)], [(13171, 13213, 13226), keys]
        )
    ]
    with ThreadPoolExecutor(4) as pool:
        weapon = list(
            pool.map(
                nearby,
                [
                    (i, j, *keys)
                    for i, j in product(range(12823, 12828), range(12827, 12832))
                    if i < j
                ],
            )
        )
        steps = list(
            pool.map(
                nearby,
                [
                    (12825, 12829, *q)
                    for q in product(
                        range(13168, 13173), range(13207, 13212), range(13229, 13234)
                    )
                ],
            )
        )
        for group in [controls, weapon, steps]:
            print(
                len(group),
                sum(t[-1] is not None and t[-1][1:3] == [91, 5776] for t in group),
                flush=True,
            )
        seeds = list(pool.map(compare, range(368001, 368065)))
    print(sum(len(t) == 6 for t in seeds))
    Path("wallendcheck.json").write_text(
        json.dumps(
            {
                "story": b[-1][:17],
                "controls": controls,
                "weapon": weapon,
                "steps": steps,
                "seeds": seeds,
            }
        )
        + "\n"
    )
