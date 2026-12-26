from bendfall import (
    Path,
    ThreadPoolExecutor,
    bend,
    json,
    keyboard,
    product,
    record,
    rows,
    run,
)


def brake(q):
    t, n, k = q
    w = bytearray(bend((822, 0, 1069))[: 2 * 1315] + bytes([1, 0]) * (k - 1315))
    w[t * 2 : 2 * (t + n)] = bytes([2, 0]) * n
    w += record[2686:]
    assert keyboard(w) == w
    return w


def test(q):
    w = brake(q)
    r = next(rows(run(w[: 2 * (q[-1] + 205)], False)))
    if r[7] and r[4] > 610000:
        return [q, r[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(1315, 1334), range(2, 13), range(1341, 1349))
        if sum(q[:2]) <= q[-1]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[13] == 41 for q, r in out), out[:3])
    Path("bendbrake.json").write_text(json.dumps(out) + "\n")
