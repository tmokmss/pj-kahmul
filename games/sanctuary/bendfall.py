from lipverify import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    record,
    rows,
    run,
)


def bend(q):
    first, down, left = q
    w = record[: 2 * first] + record[2 * 822 : 2 * 1041] + bytes([1, 0]) * (left - 1041)
    if down:
        i = 2 * (down - 1041 + first + 219)
        w = w[:i] + bytes([72, 64]) + w[i + 2 :]
    w += record[2 * 1070 : 2 * 1343]
    assert keyboard(w) == w
    return w


def test(q):
    w = bend(q)
    p = next(rows(run(w, False)))
    if p[7] and p[4] >= 315000 and p[3] < 38000:
        return [p[2] * 1535 + p[3] - p[4], q, p[:15]]


if __name__ == "__main__":
    assert bend((822, 0, 1070)) == record[:2686]
    jobs = [
        q
        for q in product(range(819, 827), [0, *range(1041, 1058)], range(1061, 1072))
        if sum(q[::2]) < 1892
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:4])
    Path("bendfall.json").write_text(json.dumps(out) + "\n")
