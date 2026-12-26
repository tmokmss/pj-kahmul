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


def gap(q):
    a, n = q
    v = ledge(a)
    w = v[: 2 * (7585 - n)] + v[2 * 7585 :]
    assert keyboard(w) == w
    return w


def test(q):
    v = gap(q)
    r = next(rows(run(v[: 2 * (8304 - q[1])], False)))
    if r[7] >= 40:
        return [q, r[:15], next(rows(run(v, False)))[:17] if r[1] == 82 else None]


if __name__ == "__main__":
    jobs = list(
        product([q for q, p in json.loads(Path("bendledge.json").read_text())], [1, 2])
    )
    with ThreadPoolExecutor(4) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    ok = [r for r in out if r[2] and r[2][1] == 91]
    print(len(jobs), len(out), len(ok), ok[:1], out[:1])
    Path("bendgap.json").write_text(json.dumps(out) + "\n")
