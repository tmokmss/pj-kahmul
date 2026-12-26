from hallcoastcheck import (
    Path,
    ThreadPoolExecutor,
    adjust,
    best,
    compare,
    counted,
    folder,
    json,
    keyboard,
    menu,
    os,
    product,
    replay,
    rows,
    run,
)
from hallrise import record, rise


def trial(q):
    delta, i, n, d = q
    if i + n + 2 > d:
        return [q, None]
    w = rise((i, n, d))
    v = bytearray(w)
    for j in range(13864, 13878):
        for k in (2 * j, 2 * j + 1):
            v[k] = v[k] & 191 | 64 * (j >= 13865 + delta)
    assert keyboard(v) == v
    if q == (0, 14349, 2, 14355):
        assert v == record
    r = next(rows(run(v, False)))
    return [q, r[:10]]


if __name__ == "__main__":
    a = list(rows(run(record)))
    b = replay(menu(adjust(record)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5753]
    controls = []
    for w in [
        best,
        record,
        record[: 2 * 13865] + bytes([2, 0]) + record[2 * 13866 :],
        record[: 2 * 13949] + record[2 * 13950 :],
    ]:
        assert keyboard(w) == w
        c = list(rows(run(w)))
        controls.append(
            [
                next(
                    (
                        p[:10]
                        for p in c
                        if p[1] == 88 and p[-1].startswith("Running(900,")
                    ),
                    None,
                ),
                c[-1][:10],
            ]
        )
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(3) as pool:
        window = list(
            pool.map(
                trial,
                product(
                    range(-1, 3), range(14347, 14352), range(1, 5), range(14353, 14358)
                ),
            )
        )
        seeds = list(
            pool.map(lambda s: compare(s, best, record), range(393001, 393065))
        )
    Path("hallrisecheck.json").write_text(
        json.dumps(
            {
                "story": b[-1][:17],
                "controls": controls,
                "window": window,
                "seeds": seeds,
            }
        )
        + "\n"
    )
    print(b[-1][:10], len(window), sum(len(r) == 4 for r in seeds))
