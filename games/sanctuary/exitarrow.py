from exitair import (
    Path,
    ThreadPoolExecutor,
    air,
    bases,
    json,
    keyboard,
    os,
    product,
    rows,
    run,
)

flights = [r[2] for r in json.loads(Path("exitair.json").read_text())]


def avoid(q):
    lead, i, j, d = q
    if not lead:
        c = flights[i]
        v = air(c)
        t = 2 * (11649 - c[0])
        w = v[:t] + bytes([1, 0]) * j + v[t:]
    else:
        w = bytearray(bases[lead])
        for t in range(i, i + j):
            k = 2 * (t - lead)
            if d:
                w[k] |= 4
            else:
                w[k] &= 127
                w[k + 1] &= 127
    assert keyboard(w) == w
    return bytes(w)


def test(q):
    v = avoid(q)
    o = len(v) // 2 - 18028
    p = next(rows(run(v[: 2 * (11649 + o)], False)))
    if p[7] < 27 or p[3] > 680 * 512 or not p[10] & 8:
        return
    r = next(rows(run(v, False)))
    return [r[1] != 91, r[2], q, p[:15], r[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [(0, i, j, 0) for i, c in enumerate(flights) for j in range(1, c[0] - 5)]
    jobs += list(
        product(
            [6, 7, 8], range(11308, 11348, 2), [2, 4, 6, 8, 10, 12, 16, 20, 26], [0, 1]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not r[0] for r in out), out[:1])
    Path("exitarrow.json").write_text(json.dumps(out) + "\n")
