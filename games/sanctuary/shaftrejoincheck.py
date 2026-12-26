import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownshort import adjust, counted, folder, menu, replay
from run import encode
from shaftrejoin import base, join, keyboard, rows, run

selected = (4, 793, 796, 800, 3)
fast = join(selected)


def compare(seed):
    result = []
    for v, offset in [(base, 0), (fast, 3)]:
        a = list(rows(run(v, seed=seed)))
        e = next((r[:15] for r in a if r[1] == 81), None)
        result.append([a[829 - offset][:15], e, a[-1][:15]])
    return result


def near(q):
    z = join(q)
    return next(rows(run(z, False)))[:15]


if __name__ == "__main__":
    assert fast == keyboard(fast) == encode(Path("shaftrejoin.txt").read_text())
    t = replay(menu(adjust(fast)), (folder / "door.dat").read_bytes())
    a, b = [list(rows(run(z))) for z in [fast, base]]
    assert counted(t) == counted(a)
    assert all(r[3:20] == s[3:20] for r, s in zip(a[1646:], b[1649:], strict=True))
    contacts = [[r[0] for r in trace[789:821] if r[10] & 8] for trace in [b, a]]
    jobs = list(product(*[range(x - 1, x + 2) for x in selected]))
    seeds = range(310001, 310065)
    with ThreadPoolExecutor(4) as pool:
        close = list(zip(jobs, pool.map(near, jobs)))
        result = dict(zip(seeds, pool.map(compare, seeds)))
    print(
        t[-1][:15],
        contacts,
        len(close),
        sum(r[1] == 91 for q, r in close),
        sum(r[1] == 91 and r[2] == 5840 for q, r in close),
    )
    print(
        [
            (
                sum(p[i][0][12:14] == [2, 1] for p in result.values()),
                sum(p[i][1] is not None for p in result.values()),
                {(p[i][2][1], p[i][2][7]) for p in result.values()},
            )
            for i in range(2)
        ]
    )
    Path("shaftrejoincheck.json").write_text(
        json.dumps(
            {"story": t[-1][:15], "contacts": contacts, "near": close, "seeds": result}
        )
        + "\n"
    )
