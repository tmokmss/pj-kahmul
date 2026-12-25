from earlytwin import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    route,
    rows,
    run,
)
from run import encode


def climb(c):
    j, h, g = c
    return route[: 2 * j] + keyboard(encode(f"lj{h} l{g} lj68"))


def test(c):
    b = climb(c)
    p = next(rows(run(b[: 2 * 9016], False)))
    if p[3] > 635 * 512 or p[7] < 30:
        return
    a = list(rows(run(b[: 2 * 9016]).split("@ 8980 ", 1)[1]))
    first = next(
        (r for r in a if r[3] < 680 * 512 and 176 * 512 <= r[4] < 186 * 512), None
    )
    return [first[0] if first else 9999, c, p[:15], first[:15] if first else None]


if __name__ == "__main__":
    jobs = list(product(range(8974, 8984), range(1, 23), range(1, 5)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(p[0] < 9999 for p in out), out[:1])
    Path("spikeaim-search.json").write_text(json.dumps(out) + "\n")
