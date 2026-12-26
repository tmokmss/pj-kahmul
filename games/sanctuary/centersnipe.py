from centerfall import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    record,
    rows,
    run,
)


def snipe(c):
    shot, d, turn, g = c
    b = bytearray(record[: 2 * 746])
    b[2 * 738 + 1] |= 1
    for t in range(746, 809):
        mask = 2 if t < d or turn <= t < g + 2 else 1
        if t < 749:
            mask |= 64
        if t == d:
            mask = 72
        if t == shot:
            mask |= 136
        if t == g:
            mask |= 128
        key = 1 if t == shot + 1 else 0
        b += keyboard(bytes([mask, key]))
    return b


def test(c):
    b = snipe(c)
    p = next(rows(run(b, False)))
    if p[7] != 50 or p[11] != 10:
        return
    return [-(p[13] + 30 * (p[12] - 1)), -p[4], c, p[:15]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(747, 753), range(750, 756), range(765, 779, 2), range(783, 802, 2)
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] <= -31 for r in out), out[:1])
    Path("centersnipe-search.json").write_text(json.dumps(out) + "\n")
