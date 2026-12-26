from pressbute import Path, bute, encode, keyboard, record
from presselbowcheck import (
    ThreadPoolExecutor,
    adjust,
    approach_press,
    counted,
    fight,
    folder,
    json,
    menu,
    os,
    paths,
    product,
    replay,
    rows,
    run,
)

best = bute((13055, 13076, 1))


def trial(s):
    fixed = next(rows(run(best, False, seed=s)))[:10]
    _, state = approach_press(s, paths)
    if state is None:
        return [s, fixed]
    result = []
    for w, k in [(record, 13057), (best, 13055)]:
        marks, v = fight(s, state, w[2 * 12680 : 2 * k])
        runs = []
        if v is not None:
            for suffix in [record[2 * 13057 :], best[2 * 13055 :]]:
                z = v + suffix
                assert keyboard(z) == z
                a = list(rows(run(z, seed=s)))
                assert a[len(v) // 2][:17] == marks[1]
                runs.append(
                    [
                        [r[1], r[2]]
                        for r in a
                        if r[0] > len(v) // 2 and r[1] != a[r[0] - 1][1]
                    ]
                    + [a[-1][:10]]
                )
        result.append([marks, runs])
    return [s, fixed, result]


def near(q):
    swap, shot, delay = q
    w = bute((swap, shot, 1))
    v = w[: 2 * (13120 + delay)] + w[2 * 13120 :]
    assert keyboard(v) == v
    return [q, next(rows(run(v, False)))[:10]]


def control(mask):
    v = bytearray(best)
    if not mask & 1:
        v[2 * 12995 : 2 * 12996] = bytes([32, 17])
    if not mask & 2:
        v[2 * 13055 + 1] &= 253
    if not mask & 4:
        v[2 * 13076 : 2 * 13077] = record[2 * 13078 : 2 * 13079]
    assert keyboard(v) == v
    a = list(rows(run(v)))
    return [
        mask,
        next((p[:17] for p in a[13000:] if p[16] == 501), None),
        a[13140][:17],
        a[-1][:17],
    ]


if __name__ == "__main__":
    assert encode(Path("pressbute.txt").read_text()) == best
    a = list(rows(run(best)))
    b = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5751]
    assert best[2 * 12995 : 2 * 12996] == bytes([168, 145])
    v = bytearray(best)
    for i in (14305, 14307):
        v[2 * i + 1] &= 252
    assert keyboard(v) == v
    c = list(rows(run(v)))
    assert c[14308:] == a[14308:]
    controls = list(map(control, range(8)))
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(3) as pool:
        window = list(
            pool.map(
                near, product(range(13053, 13058), range(13074, 13079), range(-2, 3))
            )
        )
        seeds = list(pool.map(trial, range(395001, 395065)))
    Path("pressbutecheck.json").write_text(
        json.dumps(
            {
                "story": b[-1][:17],
                "hall": [[p[:15] for p in trace[14305:14309]] for trace in (a, c)],
                "controls": controls,
                "window": window,
                "seeds": seeds,
            }
        )
        + "\n"
    )
    print(b[-1][:10], sum(len(r) == 3 for r in seeds))
