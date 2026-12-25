from plungelink import (
    Path,
    ThreadPoolExecutor,
    compact,
    current,
    json,
    keyboard,
    plunge,
    product,
    rows,
    run,
)


def fast(c):
    start, left, shot, jump, offset = c
    t = jump + offset
    b = plunge((start, left, shot, jump))[: 2 * t] + current[2 * 814 :]
    assert keyboard(b) == b
    return b


def test(c):
    b = fast(c)
    d = (len(b) - len(current)) // 2
    r = next(rows(run(b[: 2 * (1400 + d)], False)))
    if r[4] < 1300 * 512 or r[13] != 41:
        return
    p = next(rows(run(b, False)))
    return [-p[1], p[2], c, r[:15], p[:10]]


if __name__ == "__main__":
    jobs = [
        c
        for c in product(
            range(752, 756),
            range(16, 24),
            range(769, 775),
            range(777, 784),
            range(19, 25),
        )
        if c[0] + c[1] < c[3] and sum(c[-2:]) < 804
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("plungefast-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("plungefast.txt").write_text(compact(fast(out[0][2])))
