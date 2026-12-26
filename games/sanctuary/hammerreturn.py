from hammerhang import (
    Path,
    ThreadPoolExecutor,
    base,
    compact,
    hang,
    json,
    keyboard,
    product,
    rows,
    run,
)

cases = json.loads(Path("hammerhang-search.json").read_text())


def restore(c):
    k, t, skip = c
    b = hang(cases[k][2])[: 2 * 10636] + base[20858:]
    if skip:
        b[21249] &= 254
        b[21261] &= 253
    if t < 10636:
        b[2 * t + 1] &= 254
    else:
        b[2 * t + 1] |= 2
    return b


def test(c):
    b = restore(c)
    p = next(rows(run(b, False)))
    return [-p[1], p[2], c, p[:17]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(len(cases)), [10634, 10636, 10637, 10638, 10640, 10650, 10700], [0, 1]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("hammerreturn-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        b = restore(out[0][2])
        assert keyboard(b) == b
        Path("hammerreturn.txt").write_text(compact(b))
