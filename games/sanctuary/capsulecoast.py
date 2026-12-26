from capsuleturn import (
    Path,
    ThreadPoolExecutor,
    compact,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
    turn,
)


def change(q):
    d, j, h = q
    z = turn((805, 807, 1, 1, d))
    a = 837 + d - 5
    b = 1085 + d - 5
    return z[: 2 * a] + encode("l") * j + z[2 * a : 2 * b] + z[2 * (b + h) :]


def test(q):
    v = change(q)
    r = next(rows(run(v[: 2 * (1580 + q[0] - 5 + q[1] - q[2])], False)))
    if r[11:14] != [10, 2, 41]:
        return
    b = next(rows(run(v, False)))
    return [-b[1], b[2], q, r[:15], b[:15]]


if __name__ == "__main__":
    jobs = list(product(range(1, 5), range(7), range(7)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("capsulecoast-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        v = change(out[0][2])
        assert keyboard(v) == v
        Path("capsulecoast.txt").write_text(compact(v))
