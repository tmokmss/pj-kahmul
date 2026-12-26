import re

from orbitrear import base
from orbittrim import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    rows,
    run,
    shift,
)
from storyrun import adjust, counted, encode, folder, menu, replay


def compare(s):
    return [next(rows(run(v, False, seed=s)))[1:8] for v in [base, winner]]


def vary(q):
    v = shift((14990, *q))
    assert keyboard(v) == v
    return next(rows(run(v, False)))[1:19]


def eyes(v):
    a = list(rows(run(v)))
    switch = next(r for r in a if r[1] == 87 and r[16] == 400)
    hp = [
        [i, [int(x) for x in re.findall(r"\|342,\d+,\d+,(\d+),\d+", a[i][-1])]]
        for i in range(14581, 14746)
    ]
    return [switch[:19], hp, a[-1][:19]]


if __name__ == "__main__":
    winner = encode(Path("orbitshift.txt").read_text())
    assert winner == shift((14990, 15319, 15353, 15378))
    story = replay(menu(adjust(winner)), (folder / "door.dat").read_bytes())
    assert counted(story) == counted(list(rows(run(winner))))
    reset = bytearray(winner)
    reset[2 * 14589 : 2 * 14590] = base[2 * 14589 : 2 * 14590]
    controls = [eyes(v) for v in (base, winner, reset)]
    print(story[-1][:8], [(s[2], s[17], e[1:3]) for s, h, e in controls], flush=True)
    jobs = list(product(range(15317, 15322), range(15351, 15356), range(15376, 15381)))
    seeds = range(270001, 270065)
    with ThreadPoolExecutor(4) as pool:
        near = list(zip(jobs, pool.map(vary, jobs)))
        out = dict(zip(seeds, pool.map(compare, seeds)))
    print(sum(r[0] == 91 for q, r in near), {r[0] for z in out.values() for r in z})
    Path("orbitshiftcheck.json").write_text(
        json.dumps(
            {"story": story[-1][:15], "controls": controls, "near": near, "seeds": out}
        )
        + "\n"
    )
