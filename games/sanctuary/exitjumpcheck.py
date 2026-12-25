from collections import Counter

from exitjump import (
    Path,
    ThreadPoolExecutor,
    best,
    encode,
    fall,
    json,
    jump,
    keyboard,
    product,
    rows,
    run,
)

selected = encode(Path("exitjump.txt").read_text())
straight = encode(Path("exitfall.txt").read_text())


def trial(c):
    i, brake, delay = c
    b = fall((i, 0, brake, 10))
    v = b[: len(b) + 2 * delay] + best[5931 * 2 :]
    assert keyboard(v) == v
    return [c, next(rows(run(v, False)))[:10]]


def compare(s):
    return [next(rows(run(b, False, seed=s)))[:10] for b in (best, selected)]


if __name__ == "__main__":
    assert straight == fall((5895, 0, 12, 10)) + best[5931 * 2 :]
    assert selected == jump((4, 5895, 0, 11))[:-4] + best[5931 * 2 :]
    assert keyboard(selected) == selected
    controls = {}
    for name, b, k in [
        ("original", best, 6437),
        ("glide", straight, 6644),
        ("chosen", fall((5895, 0, 11, 10)) + best[5931 * 2 :], 6644),
    ]:
        for skip in [0, 2]:
            v = b[: 2 * k] + b[2 * (k + skip) :]
            a = list(rows(run(v)))
            if name == "chosen" and skip:
                assert a[6608:] == list(rows(run(selected)))[6608:]
            controls[name + str(skip)] = [
                next(r[:9] for r in a if r[1] == 82),
                [r[:9] for r in a[k : k + 5]],
                a[-1][:9],
            ]
    with ThreadPoolExecutor(5) as pool:
        timing = list(
            pool.map(trial, product(range(5893, 5898), range(9, 14), range(-4, 1)))
        )
        seeds = dict(
            zip(range(251001, 251065), pool.map(compare, range(251001, 251065)))
        )
    print(
        {k: v[-1][:3] for k, v in controls.items()},
        Counter(r[2] for c, r in timing if r[1] == 91),
        Counter((a[1], b[1]) for a, b in seeds.values()),
    )
    Path("exitjumpcheck.json").write_text(
        json.dumps({"controls": controls, "timing": timing, "seeds": seeds}) + "\n"
    )
