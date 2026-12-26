from delayrise import (
    Path,
    ThreadPoolExecutor,
    base,
    encode,
    json,
    jump,
    keyboard,
    product,
    rows,
    run,
)
from storyrun import adjust, counted, folder, menu, replay

v = encode(Path("delayrise.txt").read_text())


def timing(q):
    turn, hold, wait = q
    b = jump(([306, 346, 0, 357], turn, hold, wait, "ruj"))[: 2 * 619] + base[2 * 621 :]
    r = next(rows(run(b, False)))
    return [q, r[1], r[2], r[7]]


def seed(s):
    return next(rows(run(v, False, seed=s)))[:15]


if __name__ == "__main__":
    a = list(rows(run(v)))
    w = menu(adjust(v))
    t = replay(w, (folder / "door.dat").read_bytes())
    assert keyboard(w) == w and counted(t) == counted(a) and t[-1][1:3] == [91, 5908]
    controls = []
    for start, rearm in product((306, 326, 327), (255, 270, 300, 325, 346)):
        z = (
            jump(([start, rearm, 0, 357], 593, 14, 2, "ruj"))[: 2 * 619]
            + base[2 * 621 :]
        )
        r = next(rows(run(z, False)))
        controls.append([start, rearm, r[1], r[2], r[7]])
    seeds = range(264001, 264065)
    with ThreadPoolExecutor(5) as pool:
        tests = list(
            pool.map(timing, product(range(591, 596), range(12, 17), range(1, 6)))
        )
        results = dict(zip(seeds, pool.map(seed, seeds)))
    print(
        t[-1][:8],
        len(tests),
        sum(r[1] == 91 for r in tests),
        sum(r[1] == 91 and r[2] == 5908 for r in tests),
        sum(r[1] == 81 for r in results.values()),
    )
    Path("delaycheck.json").write_text(
        json.dumps(
            {
                "controls": controls,
                "timing": tests,
                "story": t[-1][:15],
                "seeds": results,
            }
        )
        + "\n"
    )
