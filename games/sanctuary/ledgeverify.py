from ledgecheck import (
    Path,
    ThreadPoolExecutor,
    adjust,
    counted,
    folder,
    json,
    keyboard,
    menu,
    product,
    replay,
    rows,
    run,
)
from ledgefast import fast, hold
from ledgepass import best


def control(mask):
    w = bytearray(best)
    for k, (i, j) in enumerate(
        [
            (3767, 3769),
            (4327, 4614),
            (5113, 5468),
            (5693, 5985),
            (6234, 6235),
            (6806, 7282),
        ]
    ):
        if mask & (1 << k):
            w[2 * i : 2 * j] = fast[2 * i : 2 * j]
    assert keyboard(w) == w
    if mask == 63:
        assert w == fast
    a = list(rows(run(w)))
    return [
        mask,
        [
            a[i][:15]
            for i in (5119, 5440, 5985, 6806, 7282, 7584, 7816, 8303)
            if i < len(a)
        ],
        a[-1][:17],
    ]


def trial(q):
    if q[0] + 2 > q[1]:
        return
    v = hold(q)
    r = next(rows(run(v[:16606], False)))
    return [q, r[:15], next(rows(run(v, False)))[:17] if r[1] == 82 else None]


def compare(seed):
    out = []
    for v in (best, fast):
        a = list(rows(run(v, seed=seed)))
        out.append(
            [
                next((p[:15] for p in a if p[1] == 82), None),
                a[-1][:17],
                max(p[3] for p in a if p[1] == 81),
            ]
        )
    return [seed, out]


if __name__ == "__main__":
    a = list(rows(run(fast)))
    b = replay(menu(adjust(fast)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5761]
    print(b[-1][:15], flush=True)
    with ThreadPoolExecutor(4) as pool:
        controls = list(pool.map(control, range(64)))
        near = list(
            filter(
                None,
                pool.map(
                    trial,
                    product(range(6805, 6810), range(6808, 6813), range(7268, 7273)),
                ),
            )
        )
        seeds = list(pool.map(compare, range(379001, 379065)))
    print(
        [(m, p[2]) for m, _, p in controls if p[1] == 91],
        len(near),
        sum(bool(e and e[1] == 91) for q, p, e in near),
    )
    Path("ledgeverify.json").write_text(
        json.dumps(
            {"story": b[-1][:17], "controls": controls, "window": near, "seeds": seeds}
        )
        + "\n"
    )
