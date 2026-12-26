from exitarrow import (
    Path,
    ThreadPoolExecutor,
    avoid,
    flights,
    json,
    keyboard,
    os,
    product,
    rows,
    run,
)

entries = [q for _, _, q, *_ in json.loads(Path("exitarrow.json").read_text())]
bases = [avoid(q) for q in entries]


def line(q):
    k, t, n, d = q
    w = bytearray(bases[k])
    for j in range(t, t + n):
        i = 2 * (j - flights[entries[k][1]][0])
        w[i] = w[i] & 252 | d
    assert keyboard(w) == w
    return bytes(w)


def test(q):
    v = line(q)
    o = len(v) // 2 - 18028
    a = next(rows(run(v[: 2 * (11649 + o)], False)))
    if a[7] != 27 or not a[10] & 8 or abs(a[3] - 341785) > 1000:
        return
    p = next(rows(run(v[: 2 * (12060 + o)], False)))
    gates = [s for s in p[-1].split("|") if s.startswith(("322,336", "322,368"))]
    r = (
        next(rows(run(v, False)))
        if all(s.strip().endswith(",2") for s in gates) and len(gates) == 2
        else None
    )
    return [q, a[:15], gates, r[:17] if r else None]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(range(8), range(11325, 11349), range(1, 4), [0, 1, 2])
        if line(q) != bases[q[0]]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        sum(r[-1] is not None for r in out),
        sum(bool(r[-1] and r[-1][1] == 91) for r in out),
    )
    Path("exitline.json").write_text(json.dumps(out) + "\n")
