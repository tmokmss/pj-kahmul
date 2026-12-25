from orbitburst import (
    Path,
    ThreadPoolExecutor,
    compact,
    encode,
    foe,
    json,
    keyboard,
    product,
    rows,
    run,
    start,
)


def line(c):
    t, n, key = c
    v = bytearray(start[: 2 * 13931])
    v[t * 2 : 2 * (t + n)] = keyboard(encode(key + str(n)))
    return v


def test(c):
    r = next(rows(run(line(c), False)))
    if r[7] < 3 or r[16] not in (313, 400, 401):
        return
    eyes = foe(r, 3)
    return [sum(max(0, e[3] - 899) for e in eyes), len(eyes), c, r[:19], eyes]


if __name__ == "__main__":
    jobs = list(
        product(
            range(13840, 13920, 2),
            [2, 4, 6, 8, 10, 12],
            ["rf", "rjf", "ruf", "rdf", "lf", "uf", "df", "jf"],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("orbitline-search.json").write_text(json.dumps(out[:80]) + "\n")
    Path("orbitline.txt").write_text(compact(line(out[0][2])))
