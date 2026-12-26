from shelfreach import (
    Path,
    ThreadPoolExecutor,
    fast,
    json,
    keyboard,
    product,
    rows,
    run,
)


def glide(q):
    hold, travel, delay, air = q
    off = fast[2 * 8612 : 2 * 8831]
    z = (
        fast[: 2 * 8849]
        + bytes([65, 64]) * hold
        + bytes([1, 0])
        + bytes([65, 64]) * travel
    )
    for n in (delay, air):
        z += off + bytes([1, 0]) * n
    assert keyboard(z) == z
    return z


def test(q):
    z = glide(q)
    p = next(rows(run(z, False)))
    if p[7] == 40 and p[3] <= 2018 * 512 and p[4] < 120 * 512:
        return [p[2] + (p[4] - 55 * 512) / 1535, q, p[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(13, 25), range(1, 46), range(0, 9, 2), range(0, 10, 2))
        if 70 <= sum(q) + 7 <= 75
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("shelfglide.json").write_text(json.dumps(out) + "\n")
