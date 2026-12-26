from collections import Counter

from hammerdrum import (
    Path,
    ThreadPoolExecutor,
    base,
    drum,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)

selected = encode(Path("hammerdrum.txt").read_text())


def fast(c):
    start, stop, shift = c
    b = drum((start, stop - start, 0, 0))
    w = (
        b[: 2 * (10429 + (stop - start - 23) * 2 + shift)]
        + base[2 * 10384 :]
        + bytes(80)
    )
    assert keyboard(w) == w
    return [c, next(rows(run(w, False)))[:10]]


def compare(s):
    return [next(rows(run(b, False, seed=s)))[:10] for b in (base, selected)]


if __name__ == "__main__":
    assert selected == drum((10348, 23, 0, 0))[: 2 * 10429] + base[2 * 10384 :]
    with ThreadPoolExecutor(4) as pool:
        timing = list(
            pool.map(
                fast, product(range(10346, 10351), range(10369, 10374), range(-2, 3))
            )
        )
        seeds = dict(
            zip(range(254001, 254065), pool.map(compare, range(254001, 254065)))
        )
    print(
        Counter(r[2] for c, r in timing if r[1] == 91),
        Counter((p[1], q[1]) for p, q in seeds.values()),
    )
    Path("hammerdrumcheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
