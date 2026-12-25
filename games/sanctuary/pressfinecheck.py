from collections import Counter

from pressrise import (
    Path,
    ThreadPoolExecutor,
    best,
    json,
    keyboard,
    product,
    rise,
    rows,
    run,
)
from run import encode


def route(c):
    return rise(c)[:19710] + best[19714:]


selected = route((9745, 4, 47))


def seed(s):
    return [next(rows(run(v, False, seed=s)))[:10] for v in (best, selected)]


def timing(c):
    return c, next(rows(run(route(c), False)))[:10]


if __name__ == "__main__":
    assert selected == keyboard(selected) == encode(Path("pressfine.txt").read_text())
    assert route((9753, 5, 45))[:19710] == best[:19710]
    with ThreadPoolExecutor(6) as pool:
        times = list(
            pool.map(timing, product(range(9743, 9748), range(2, 7), range(45, 50)))
        )
        samples = dict(
            zip(range(240001, 240065), pool.map(seed, range(240001, 240065)))
        )
    print(
        Counter(r[2] for c, r in times if r[1] == 91),
        Counter((x[1], y[1]) for x, y in samples.values()),
    )
    data = {"timing": times, "seeds": samples}
    for name, v in zip(
        ["old", "new", "rollback"], [best, selected, route((9753, 5, 45))]
    ):
        a = list(rows(run(v)))
        data[name] = [r[:17] for r in a[9745:9858:5]] + [a[-1][:17]]
        print(name, a[-1][:9])
    Path("pressfinecheck.json").write_text(json.dumps(data) + "\n")
