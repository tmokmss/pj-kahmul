import os

from driftbrake import (
    Path,
    ThreadPoolExecutor,
    brake,
    json,
    keyboard,
    new,
    product,
    rows,
    run,
)
from driftrockcheck import best
from pulsefinishcheck import adjust, counted, encode, folder, menu, replay

fast = brake((6073, 2, 6322, 1))[:13610] + new[13178:]


def compare(s):
    return [next(rows(run(z, False, seed=s)))[:15] for z in (best, fast)]


def test(q):
    i, j, k = q
    z = bytearray(fast)
    for t in range(6068, 6077):
        z[2 * t] = (z[2 * t] & 188) + (1 if t == i else 2) + 64 * (t != j)
        z[2 * t + 1] = (z[2 * t + 1] & 191) + 64 * (t != j)
    for t in range(6324, 6336):
        z[2 * t] = (z[2 * t] & 252) + (2 if t < k else 1 if t < k + 6 else 0)
    assert keyboard(z) == z
    if q == (6068, 6075, 6324):
        assert z == fast
    return next(rows(run(z, False)))[:17]


def hits(v):
    a = list(rows(run(v[: 2 * 6320])))
    return [
        r[:11]
        + [[t for t in r[-1].split("|") if t.startswith(("279,2299,", "279,2363,"))]]
        for r in a
        if r[2] in (1454, 1518, 1519, 1520) and r[2] != a[r[0] - 1][2]
    ]


if __name__ == "__main__":
    assert fast == keyboard(fast) == encode(Path("driftbrake.txt").read_text())
    a = list(rows(run(fast)))
    t = replay(menu(adjust(fast)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(t)
    b = list(rows(run(new)))
    first = 1 + max(i for i in range(6589, len(b)) if b[i][3:20] != a[i + 216][3:20])
    print(t[-1][:15], first, flush=True)
    seeds = range(326001, 326065)
    jobs = list(product(range(6068, 6073), range(6073, 6078), range(6324, 6329)))
    with ThreadPoolExecutor(4) as pool:
        fixed = dict(zip(seeds, pool.map(compare, seeds)))
        near = list(zip(jobs, pool.map(test, jobs)))
    print(
        {(r[1], r[7]) for pair in fixed.values() for r in pair},
        sum(r[1] == 91 for q, r in near),
    )
    os.environ["HAZARDS"] = "1"
    obs = [hits(v) for v in [best, brake((6073, 2, 6322, 0)), fast]]
    Path("driftbrakecheck.json").write_text(
        json.dumps(
            {
                "story": t[-1][:15],
                "match": first,
                "fixed": fixed,
                "near": near,
                "rock": obs,
            }
        )
        + "\n"
    )
