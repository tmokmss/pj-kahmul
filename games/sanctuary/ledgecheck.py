import os

from bendpass import best as old
from ledgepass import best, finish
from ledgestone import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    ledge,
    product,
    rows,
    run,
)
from lipverify import adjust, counted, folder, menu, replay


def compare(seed):
    result = []
    for v in (old, best):
        a = list(rows(run(v, seed=seed)))
        result.append(
            [
                a[7282][:15] if len(a) > 7282 else None,
                next((p[:15] for p in a if p[1] == 82), None),
                a[-1][:17],
            ]
        )
    return [seed, result]


def trial(q):
    end, jump, boost = q
    v = finish((end, jump, boost, 2), 1)
    r = next(rows(run(v[:16606], False)))
    return [q, r[:15], next(rows(run(v, False)))[:17] if r[1] == 82 else None]


def control(n):
    w = ledge((7282, 7512, 7531, 2))
    i = 7346
    w[2 * i : 2 * (i + 155 + n)] = bytes([2, 0]) * n + w[2 * i : 2 * (i + 155)]
    del w[15168:15170]
    if n == 7:
        assert w == best
    assert keyboard(w) == w
    a = list(rows(run(w)))
    p = next(r for r in a if r[2] == 1439)
    return [
        n,
        p[:22],
        [z for z in p[-1].split(" |") if z.startswith(("279,2299,", "279,2363,"))],
        a[7574][:15],
        a[7660][:15],
        a[8303][:15],
        a[-1][:17],
    ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    a = list(rows(run(best)))
    b = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5762]
    tests = [control(i) for i in range(9)]
    print(b[-1][:15], [(r[0], r[2], r[-1][1:3]) for r in tests], flush=True)
    with ThreadPoolExecutor(4) as pool:
        near = list(
            pool.map(
                trial, product(range(7280, 7285), range(7510, 7515), range(7529, 7534))
            )
        )
        seeds = list(pool.map(compare, range(378001, 378065)))
    Path("ledgecheck.json").write_text(
        json.dumps(
            {"story": b[-1][:15], "controls": tests, "window": near, "seeds": seeds}
        )
        + "\n"
    )
