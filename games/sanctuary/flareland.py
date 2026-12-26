from flarecoast import (
    Path,
    ThreadPoolExecutor,
    coast,
    compact,
    json,
    keyboard,
    product,
    rows,
    run,
)


def land(q):
    start, stop, skip, turn = q
    v = bytearray(coast((start, stop, skip)))
    v[2 * (stop + 65)] = 32 + turn
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = land(q)
    i = 11000 - q[2]
    r = next(rows(run(v[: 2 * i], False)))
    if r[16] != 101:
        return
    e = next(rows(run(v, False)))
    return [-e[1], e[2], q, r[:17], e[:17]]


if __name__ == "__main__":
    jobs = [
        (i, j, n, d)
        for i, j, n, d in product(
            range(10691, 10699), range(10727, 10742), range(15, 23), [1, 2]
        )
        if j - i <= 42 and j <= 10759 - n
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("flareland-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("flareland.txt").write_text(compact(land(out[0][2])))
