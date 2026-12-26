from exitline import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    line,
    os,
    product,
    rows,
    run,
)

positions = {r[1][3]: r[0] for r in json.loads(Path("exitline.json").read_text())}
bases = {k: line(q) for k, q in positions.items()}


def change(q):
    k, f, g = q
    v = bytearray(bases[k])
    o = len(v) // 2 - 18028
    for i in [11682, 11701, f, g]:
        j = 2 * (i + o)
        for t in [j, j + 1]:
            v[t] = v[t] & 127 | 128 * (i in (f, g))
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = change(q)
    o = len(v) // 2 - 18028
    p = next(rows(run(v[: 2 * (12060 + o)], False)))
    gates = [s for s in p[-1].split("|") if s.startswith(("322,336", "322,368"))]
    if len(gates) != 2 or not all(s.strip().endswith(",2") for s in gates):
        return
    r = next(rows(run(v, False)))
    return [r[1] != 91, r[2], q, p[:15], r[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(sorted(bases)[:30], range(11680, 11685), range(11698, 11705)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not r[0] for r in out), out[:1])
    Path("exitdouble.json").write_text(json.dumps(out) + "\n")
