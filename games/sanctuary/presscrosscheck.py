from presscrossfire import Path, encode, keyboard, record, winner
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
from pressweave import weave


def trial(s):
    fixed = next(rows(run(winner, False, seed=s)))[:10]
    _, state = approach_press(s, paths)
    if state is None:
        return [s, fixed]
    out = []
    for w, k in [(record, 13057), (winner, 13058)]:
        marks, v = fight(s, state, w[2 * 12680 : 2 * k])
        if v is None:
            out.append([marks, [], None])
            continue
        z = v + w[2 * k :]
        assert keyboard(z) == z
        a = list(rows(run(z, seed=s)))
        assert a[len(v) // 2][:17] == marks[1]
        out.append(
            [
                marks,
                [
                    [r[1], r[2]]
                    for r in a
                    if r[1] != a[r[0] - 1][1] and r[0] > len(v) // 2
                ],
                a[-1][:10],
            ]
        )
    return [s, fixed, out]


def near(q):
    i, j, d = q
    w = weave((i, i, d))
    v = w[: 2 * (13058 + j)] + record[2 * 13057 :]
    assert keyboard(v) == v
    if q == (12991, 0, 0):
        assert v == winner
    p = next(rows(run(v, False)))
    return [q, p[:17]]


if __name__ == "__main__":
    assert encode(Path("presscrossfire.txt").read_text()) == winner
    a = list(rows(run(winner)))
    b = replay(menu(adjust(winner)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5752]
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(3) as pool:
        window = list(
            pool.map(near, product(range(12987, 12996, 2), range(-2, 3), range(2)))
        )
        out = list(pool.map(trial, range(394001, 394065)))
    Path("presscrosscheck.json").write_text(
        json.dumps({"story": b[-1][:17], "window": window, "seeds": out}) + "\n"
    )
    print(b[-1][:10], len(window), sum(len(r) == 3 for r in out))
