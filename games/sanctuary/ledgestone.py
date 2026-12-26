from bendledge import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    ledge,
    product,
    rows,
    run,
)


def stone(q):
    end = q[0]
    v = ledge(q)
    n = 7289 - end
    i = end + 64
    v[2 * i : 2 * (i + 155 + n)] = bytes([2, 0]) * n + v[2 * i : 2 * (i + 155)]
    assert keyboard(v) == v
    return v


def test(q):
    v = stone(q)
    p = next(rows(run(v[: 2 * 7585], False)))
    if p[7] == 40 and p[3] >= 1184900 and p[4] < 90000:
        ends = []
        for n in (1, 2):
            w = v[: 2 * (7585 - n)] + v[2 * 7585 :]
            r = next(rows(run(w[: 2 * (8304 - n)], False)))
            ends.append(
                [r[:15], next(rows(run(w, False)))[:17] if r[1] == 82 else None]
            )
        return [q, p[:15], ends]


if __name__ == "__main__":
    jobs = list(
        product(range(7280, 7290), range(7508, 7518), range(7527, 7538), [1, 2])
    )
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sorted(out, key=lambda r: -r[1][3])[:1])
    Path("ledgestone.json").write_text(json.dumps(out) + "\n")
