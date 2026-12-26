import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from splashface import b
from stairgate import gate
from storyrun import adjust, counted, folder, menu, replay

winner = encode(Path("stairgate.txt").read_text())


def pair(s):
    return [next(rows(run(z, False, seed=s)))[1:15] for z in (b, winner)]


def near(q):
    i, j, k = q
    z = gate((i, j, k, 12288, 12293))
    assert keyboard(z) == z
    return next(rows(run(z, False)))[1:15]


def detail(a):
    return [
        next(r[:17] for r in a if r[0] >= 11849 and r[6] == -1248),
        next(r[:17] for r in a if r[-1].startswith("Msg(900,") and r[1] == 88),
        next((r[:17] for r in a if r[1] == 87), None),
        a[-1][:17],
    ]


if __name__ == "__main__":
    assert winner == keyboard(winner) == gate((12216, 12250, 12267, 12288, 12293))
    a = list(rows(run(winner)))
    old = list(rows(run(b)))
    t = replay(menu(adjust(winner)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(t)
    prior = b[: 2 * 11852] + winner[2 * 11852 :]
    after = winner[: 2 * 11852] + b[2 * 11852 :]
    controls = [
        detail(x) for x in [old, a, list(rows(run(prior))), list(rows(run(after)))]
    ]
    print(t[-1][:15], [(x[0][5], x[1][2], x[-1][1:3]) for x in controls], flush=True)
    diff = next(
        (
            (u[:20], w[:20])
            for u, w in zip(old[12331:], a[12327:])
            if u[3:20] != w[3:20]
        ),
        None,
    )
    cases = list(product(range(12214, 12219), range(12248, 12253), range(12265, 12270)))
    seeds = range(282001, 282065)
    with ThreadPoolExecutor(4) as pool:
        trials = list(zip(cases, pool.map(near, cases)))
        out = dict(zip(seeds, pool.map(pair, seeds)))
    print(
        sum(r[0] == 91 for _, r in trials),
        {r[0] for group in out.values() for r in group},
        diff,
    )
    Path("stairverify.json").write_text(
        json.dumps(
            {
                "story": t[-1][:15],
                "controls": controls,
                "near": trials,
                "seeds": out,
                "diff": diff,
            }
        )
        + "\n"
    )
