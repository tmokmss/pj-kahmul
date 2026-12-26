from ledgeslope import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    rows,
    run,
    slope,
)

base = slope((5693, 5724, 5765))


def ramp(q):
    jump, boost, t = q
    v = bytearray(base)
    for i in range(6806, 6822):
        v[2 * i : 2 * i + 2] = (
            bytes([66, 64]) if i >= jump and i != boost - 1 else bytes([2, 0])
        )
    for i in range(7266, 7282):
        v[2 * i : 2 * i + 2] = (
            bytes([66, 64]) if i >= t and i != t + 1 else bytes([2, 0])
        )
    assert keyboard(v) == v
    return v


def test(q):
    v = ramp(q)
    p = next(rows(run(v[: 2 * 7282], False)))
    if p[7] == 40 and p[3] >= 1055000:
        a = list(rows(run(v)))
        return [q, p[:15], a[7512][:15], a[7584][:15], a[-1][:15]]


if __name__ == "__main__":
    assert ramp((6806, 6810, 7271)) == base
    jobs = [
        q
        for q in product(range(6807, 6811), range(6809, 6821), range(7267, 7279))
        if q[1] >= q[0] + 2
    ]
    with ThreadPoolExecutor(4) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sorted(out, key=lambda r: -r[3][3])[:1])
    Path("ledgeramp.json").write_text(json.dumps(out) + "\n")
