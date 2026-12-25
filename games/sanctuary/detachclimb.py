from detachvault import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
    vault,
    w,
)

best = encode(Path("detachclimb.txt").read_text())


def timing(c):
    h, u, j = c
    b = vault((1, h, 1, u, j))
    a = next((r for r in rows(run(b)) if r[-1].startswith("Running(900")), None)
    if a:
        r = next(rows(run(b[: 2 * a[0]] + w[904:], False)))
        return [c, a[:9], r[:9]]
    return [c, None, None]


def seed(s):
    result = []
    for b in [w, best]:
        a = list(rows(run(b[:4000], seed=s)))
        result.append(
            [
                next((p[2] for p in a if p[1] == 81), None),
                next(rows(run(b, False, seed=s)))[:8],
            ]
        )
    return result


if __name__ == "__main__":
    assert keyboard(best) == best == vault((1, 23, 1, 15, 1))[:1290] + w[904:]
    with ThreadPoolExecutor(5) as pool:
        times = list(
            pool.map(timing, product(range(21, 26), range(13, 18), range(1, 6)))
        )
        seeds = dict(zip(range(236001, 236065), pool.map(seed, range(236001, 236065))))
    Path("detachclimb-check.json").write_text(
        json.dumps({"timing": times, "seeds": seeds}) + "\n"
    )
