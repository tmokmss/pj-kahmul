from collections import Counter

from plungefast import (
    Path,
    ThreadPoolExecutor,
    compact,
    current,
    fast,
    json,
    keyboard,
    product,
    rows,
    run,
)
from run import encode


def test(c):
    drop, shoot, jump = c
    b = fast((drop, left, shoot, jump, offset))
    return [c, next(rows(run(b, False)))[:10]]


def compare(seed):
    return [next(rows(run(b, False, seed=seed)))[:10] for b in (current, selected)]


if __name__ == "__main__":
    results = json.loads(Path("plungefast-search.json").read_text())
    if results and results[0][0] == -91:
        case = results[0][2]
        name = "plungefast"
    else:
        case = (754, 20, 770, 784, 20)
        name = "plungelink"
    drop, left, shoot, jump, offset = case
    selected = fast(case)
    assert (
        selected
        == keyboard(selected)
        == encode(Path(name + ".txt").read_text())
        == encode(compact(selected))
    )
    with ThreadPoolExecutor(6) as pool:
        timing = list(
            pool.map(
                test,
                product(
                    range(drop - 2, drop + 3),
                    range(shoot - 2, shoot + 3),
                    range(jump - 2, jump + 3),
                ),
            )
        )
        seeds = dict(
            zip(range(247001, 247065), pool.map(compare, range(247001, 247065)))
        )
    print(
        name,
        case,
        Counter(r[2] for c, r in timing if r[1] == 91),
        Counter((a[1], b[1]) for a, b in seeds.values()),
    )
    Path("plungecheck.json").write_text(
        json.dumps({"case": case, "timing": timing, "seeds": seeds}) + "\n"
    )
