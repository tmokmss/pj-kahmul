import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from dropdive import best, dive
from keymap import keyboard
from run import rows, run
from select_run import compact
from storyrun import adjust, counted, folder, menu, replay

new = dive((11085, 11100, 11126, 0))[:22256] + best[22258:]


def pair(seed):
    return [next(rows(run(z, False, seed=seed)))[1:15] for z in (best, new)]


if __name__ == "__main__":
    assert keyboard(new) == new
    Path("dropcenter.txt").write_text(compact(new))
    t = replay(menu(adjust(new)), (folder / "door.dat").read_bytes())
    a = list(rows(run(new)))
    b = list(rows(run(best)))
    assert counted(t) == counted(a)
    diffs = [
        (r[:20], s[:20])
        for r, s in zip(a, b[1:])
        if r[0] >= 11192 and r[3:20] != s[3:20]
    ]
    data = {}
    for i in [0, *range(11122, 11129)]:
        z = dive((11085, 11100, i, 0))
        r = list(rows(run(z[:22262]).split("@ 11120 ", 1)[1]))
        v = z[: 2 * (11129 + r[-1][2] - 3627)] + best[22258:] if r[-1][2] <= 3627 else z
        data[i] = [
            [p[:11] + [p[-1].split("|")[0]] for p in r],
            next(rows(run(v, False)))[:15],
        ]
    seeds = range(296001, 296065)
    with ThreadPoolExecutor(3) as pool:
        out = dict(zip(seeds, pool.map(pair, seeds)))
    print(
        t[-1][:15],
        len(diffs),
        [(k, e[1:3]) for k, (_, e) in data.items()],
        {(r[0], r[6]) for group in out.values() for r in group},
    )
    Path("dropcenter-check.json").write_text(
        json.dumps(
            {
                "story": t[-1][:15],
                "diff_count": len(diffs),
                "first": diffs[:1],
                "near": data,
                "seeds": out,
            }
        )
        + "\n"
    )
