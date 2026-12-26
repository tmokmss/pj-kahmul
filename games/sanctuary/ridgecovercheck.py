import os

from archverify import gates
from ridgecover import pair, start
from ridgeprime import base
from shaftrejoincheck import (
    Path,
    ThreadPoolExecutor,
    adjust,
    counted,
    encode,
    fast,
    folder,
    json,
    keyboard,
    menu,
    product,
    replay,
    rows,
    run,
)

best = pair((9241, 128))


def shots(q):
    i, j = q
    z = bytearray(base)
    for k in (i, j):
        z[2 * k] |= 128
        z[2 * k + 1] |= 128
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    return next(rows(run(shots(q), False)))[:15]


def compare(s):
    return [next(rows(run(v, False, seed=s)))[:15] for v in (fast, best)]


if __name__ == "__main__":
    assert best == shots((8249, 9241)) == encode(Path("ridgecover.txt").read_text())
    t = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    a, b = [list(rows(run(z))) for z in (best, fast)]
    assert counted(t) == counted(a)
    assert all(x[3:20] == y[3:20] for x, y in zip(a[10491:], b[10490:], strict=True))
    jobs = list(product(range(8244, 8255), range(9236, 9247)))
    seeds = range(313001, 313065)
    with ThreadPoolExecutor(4) as pool:
        near = list(zip(jobs, pool.map(test, jobs)))
        result = dict(zip(seeds, pool.map(compare, seeds)))
    os.environ["HAZARDS"] = "1"
    controls = [gates(z) for z in (fast, base, start, shots((9241, 9241)), best)]
    print(
        t[-1][:15],
        len(near),
        sum(r[1] == 91 for q, r in near),
        {(r[1], r[7]) for group in result.values() for r in group},
    )
    print([c[0] for c in controls])
    Path("ridgecovercheck.json").write_text(
        json.dumps(
            {"story": t[-1][:15], "gates": controls, "near": near, "seeds": result}
        )
        + "\n"
    )
