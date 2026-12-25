import os
from collections import Counter

from mesapair import pair
from mesawait import (
    Path,
    ThreadPoolExecutor,
    base,
    connect,
    json,
    keyboard,
    product,
    rows,
    run,
    selected,
)
from run import encode

best = connect((9750, 18, "."), 10041)


def seed(s):
    return [next(rows(run(v, False, seed=s)))[:10] for v in (selected, best)]


def timing(c):
    j, i, d = c
    v = pair(((0, j, 5), i, d))[: 2 * 8638] + best[2 * 8638 :]
    assert v == keyboard(v)
    return [c, next(rows(run(v, False)))[:10]]


def report(v):
    a = list(rows(run(v)))
    bombs = {}
    hits = []
    for r in a[8000:]:
        if r[1] != 82:
            break
        if r[7] != a[r[0] - 1][7]:
            hits.append(r[:15])
        for tag in r[-1].split("|"):
            if tag.startswith(
                ("322,864,184,", "322,672,200,")
            ) and tag.strip().endswith(",2"):
                bombs.setdefault(tag.split(",")[1], r[:15])
    return {"bombs": bombs, "hits": hits, "end": a[-1][:10]}


if __name__ == "__main__":
    assert best == keyboard(best) == encode(Path("mesawait.txt").read_text())
    assert pair(((0, 8578, 5), 8607, 5))[: 2 * 8638] == best[: 2 * 8638]
    with ThreadPoolExecutor(6) as pool:
        times = list(
            pool.map(timing, product(range(8576, 8581), range(8605, 8610), range(3, 8)))
        )
        samples = dict(
            zip(range(241001, 241065), pool.map(seed, range(241001, 241065)))
        )
    print(
        Counter(p[2] for c, p in times if p[1] == 91),
        Counter((x[1], y[1]) for x, y in samples.values()),
    )
    os.environ["HAZARDS"] = "1"
    result = {
        "timing": times,
        "seeds": samples,
        "old": report(selected),
        "new": report(best),
        "restore": report(base),
    }
    Path("mesacheck.json").write_text(json.dumps(result) + "\n")
