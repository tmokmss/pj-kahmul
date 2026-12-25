from farready import Path, ThreadPoolExecutor, json, os, product, ready, rows, run


def cross(c):
    j, z, a, d = c
    v = ready((a, d, 0))
    for i in range(8380, 8402):
        key = 64 if j <= i < z or i > z else 0
        for k in (i * 2, i * 2 + 1):
            v[k] = v[k] & 191 | key
    return v


def test(c):
    v = cross(c)
    p = next(rows(run(v[: 2 * 8458], False)))
    s = next(r for r in p[-1].split("|") if r.startswith("322,864,"))
    return [int(s.split(",")[3]), c, p[2:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = [
        c
        for c in product(
            range(8381, 8389), range(8386, 8401), range(8396, 8427, 3), [4, 6]
        )
        if c[0] < c[1]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(r[0] <= 968 for r in out), out[:2])
    Path("rockpair-search.json").write_text(json.dumps(out) + "\n")
