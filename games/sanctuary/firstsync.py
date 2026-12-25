from elbowshelfcheck import (
    Path,
    ThreadPoolExecutor,
    chosen,
    json,
    keyboard,
    product,
    rows,
    run,
)


def change(c):
    start, end, j, aim = c
    v = bytearray(chosen[: 2 * 12944])
    for t in range(12832, 12908):
        if t % 2 == 0:
            v[2 * t + 1] = (v[2 * t + 1] & 252) | (
                (1 if t % 4 == 0 else 2) if start <= t < end else 0
            )
        if 12843 <= t < 12850:
            for k in [2 * t, 2 * t + 1]:
                v[k] = v[k] & 191 | 64 * (t < 12843 + j)
        if 12838 <= t < 12875 and aim:
            v[2 * t] = v[2 * t] & 243 | (8 if t < aim else 4)
    assert v == keyboard(v)
    return v


def test(c):
    b = change(c)
    p = next(rows(run(b, False)))
    if "WaitTicks(900," not in p[-1]:
        return
    return [int(p[-1].split(",")[2].split(")")[0]), c, p[:15]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(12832, 12861, 4),
            range(12876, 12909, 4),
            [0, 1, 3, 5, 7],
            [0, 12850, 12860, 12868, 12875],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("firstsync-search.json").write_text(json.dumps(out) + "\n")
