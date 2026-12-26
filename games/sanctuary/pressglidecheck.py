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
from pressglide import Path, best, floating, keyboard, record


def trial(s):
    fixed = next(rows(run(record, False, seed=s)))[:10]
    _, state = approach_press(s, paths)
    if state is None:
        return [s, fixed]
    out = []
    for w, k in [(best, 13055), (record, 13052)]:
        marks, v = fight(s, state, w[2 * 12680 : 2 * k])
        end = []
        if v is not None:
            z = v + w[2 * k :]
            assert keyboard(z) == z
            a = list(rows(run(z, seed=s)))
            assert a[len(v) // 2][:17] == marks[1]
            end = [p[:10] for p in a[len(v) // 2 :] if p[1] != a[p[0] - 1][1]] + [
                a[-1][:10]
            ]
        out.append([marks, end])
    return [s, fixed, out]


if __name__ == "__main__":
    a = list(rows(run(record)))
    b = replay(menu(adjust(record)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5750]
    checks = []
    for x, n in product((13020, 13022), (1, 2, 3)):
        v = floating((0, 13010, x, n))
        trace = list(rows(run(v)))
        h = next((p for p in trace[13022:] if p[16] == 501), None)
        if h is None:
            checks.append([x, n, None, trace[-1][:10], [trace[-1][:17]]])
            continue
        z = v[: 2 * h[0]] + best[2 * 13055 :]
        assert keyboard(z) == z
        end = next(rows(run(z, False)))
        checks.append(
            [
                x,
                n,
                h[:17],
                end[:10],
                [p[:17] for p in trace[13022 : h[0] + 1] if p[22] == 7],
            ]
        )
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(3) as pool:
        seeds = list(pool.map(trial, range(396001, 396065)))
    Path("pressglidecheck.json").write_text(
        json.dumps({"story": b[-1][:17], "checks": checks, "seeds": seeds}) + "\n"
    )
    print(b[-1][:10], [(x, n, h and h[2], e[1:3]) for x, n, h, e, _ in checks])
