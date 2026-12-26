from hallcoast import (
    Path,
    ThreadPoolExecutor,
    coast,
    encode,
    json,
    keyboard,
    off,
    on,
    product,
    rows,
    run,
    winner,
)
from presselbowcheck import adjust, approach_fall, counted, folder, menu, os, replay

best = coast((14350, 3, 14356))


def compare(s, old, new):
    fixed = next(rows(run(new, False, seed=s)))[:10]
    states, v = approach_fall(s)
    if v is None:
        return [s, fixed, states]
    stats = []
    for w in [old, new]:
        z = v + w[2 * 13057 :]
        assert keyboard(z) == z
        a = list(rows(run(z, seed=s)))
        assert a[len(v) // 2][:17] == states[1]
        stats.append(
            [
                *[next((p[:12] for p in a if p[1] == m), None) for m in (85, 88, 87)],
                a[-1][:12],
            ]
        )
    return [s, fixed, states, stats]


def near(q):
    i, n, d = q
    if i + n + 2 > d:
        return [q, None]
    w = coast(q)
    return [q, next(rows(run(w, False)))[:10]]


if __name__ == "__main__":
    assert best == encode(Path("hallcoast.txt").read_text())
    a = list(rows(run(best)))
    b = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5754]
    controls = []
    for w in [
        winner,
        winner[: 2 * 14356] + winner[2 * 14358 :],
        best[:28700]
        + best[28700:].replace(off, encode(". e")).replace(on, encode(". e")),
        best[:28700] + best[28700:].replace(on, encode(". e")),
        best,
    ]:
        assert keyboard(w) == w
        c = list(rows(run(w)))
        controls.append([c[len(w) // 2 - (len(winner) // 2 - 14359)][:23], c[-1][:17]])
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(3) as pool:
        window = list(
            pool.map(
                near, product(range(14348, 14353), range(1, 6), range(14354, 14359))
            )
        )
        out = list(pool.map(lambda s: compare(s, winner, best), range(392001, 392065)))
    print([p[1][1:3] for p in controls], sum(len(r) == 4 for r in out))
    Path("hallcoastcheck.json").write_text(
        json.dumps(
            {"story": b[-1][:17], "controls": controls, "window": window, "seeds": out}
        )
        + "\n"
    )
