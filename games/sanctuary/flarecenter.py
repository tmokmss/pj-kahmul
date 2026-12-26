from flareexit import (
    Path,
    ThreadPoolExecutor,
    encode,
    exitkeys,
    json,
    keyboard,
    lift,
    product,
    rows,
    run,
    setup,
)


def prefix():
    base = lift(*setup(329030), (218, 3, "r", "d"))
    v = exitkeys(base, (144, 1390, 60, "r"))
    i = next(r[0] for r in rows(run(v, seed=329030)) if r[1] == 87 and r[16] == 400)
    return v[: 2 * i]


def center(base, q):
    t, n, weapon = q
    return base + keyboard(encode(f"uf{t} luf{n} {weapon} uf600 f400"))


def test(q):
    v = center(base, q)
    r = next(rows(run(v, False, seed=329030)))
    return [-r[1], r[15], r[2], q, r[:19]]


if __name__ == "__main__":
    base = prefix()
    with ThreadPoolExecutor(4) as pool:
        out = sorted(
            pool.map(test, product(range(558, 701, 10), range(33, 54, 2), ["u", "up"]))
        )
    print(len(out), sum(r[0] == -91 for r in out), out[:2])
    Path("flarecenter.json").write_text(json.dumps(out) + "\n")
