from pulsefinishcheck import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    new,
    product,
    rows,
    run,
)


def lift(q):
    release, cut, hold = q
    v = (
        new[: 2 * 4194]
        + keyboard(encode("rjo")) * (release - 4194)
        + encode("r")
        + keyboard(encode("rjo")) * (4268 - cut - release - 1)
        + new[2 * 4268 : 2 * 4488]
        + keyboard(encode("rjo")) * hold
        + new[2 * 4496 :]
    )
    assert keyboard(v) == v
    return v


def test(q):
    v = lift(q)
    r = next(rows(run(v[: 2 * (4736 - q[1] + q[2] - 8)], False)))
    return [-r[3], q, r[:15]]


if __name__ == "__main__":
    jobs = list(product(range(4221, 4238), range(5), range(5, 11)))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(out[:2])
    Path("driftlift-search.json").write_text(json.dumps(out) + "\n")
