from collections import Counter
from itertools import product

from run import encode
from trimlimit import v
from trimstack import Path, ThreadPoolExecutor, json, rows, run, selected, stack
from verify import inspect

choice = (811, 1997, 9896, 10145, 10996, 14785)
join = encode(Path("trimjoin.txt").read_text())


def trial(c):
    a, b, d = c
    keys = selected
    for i, n in [(d, 1), (10996, 2), (10145, 1), (b, 5), (1997, 1), (a, 1)]:
        keys = keys[: 2 * i] + keys[2 * (i + n) :]
    return [c, next(rows(run(keys, False)))[:10]]


def compare(s):
    return [next(rows(run(b, False, seed=s)))[:10] for b in (selected, join, v)]


if __name__ == "__main__":
    assert stack(choice)[: len(v)] == v
    assert stack((9894, 10996)) == join
    controls = {}
    for i in choice:
        b = stack([k for k in choice if k != i])
        controls[i] = inspect(run(b), b)["splits"]
    with ThreadPoolExecutor(3) as pool:
        timing = list(
            pool.map(
                trial, product(range(809, 814), range(9894, 9899), range(14783, 14788))
            )
        )
        seeds = dict(
            zip(range(252001, 252065), pool.map(compare, range(252001, 252065)))
        )
    print(
        {k: d["saved"][1] for k, d in controls.items()},
        Counter(r[2] for c, r in timing if r[1] == 91),
        Counter(tuple(r[1] for r in a) for a in seeds.values()),
    )
    Path("trimsixcheck.json").write_text(
        json.dumps({"controls": controls, "timing": timing, "seeds": seeds}) + "\n"
    )
