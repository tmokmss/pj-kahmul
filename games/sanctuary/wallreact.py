import os

from wallendcheck import (
    Path,
    ThreadPoolExecutor,
    approach,
    carry,
    json,
    keyboard,
    new,
    product,
    rows,
    run,
    wall,
)


def reach(s):
    _, _, hit, fall, start = approach(carry(s))
    v = (
        start
        + bytes([65, 64]) * (fall[8] - 2)
        + wall[2 * 12438 : 2 * 12657]
        + bytes([1, 0]) * 120
    )
    a = list(rows(run(v, seed=s)))
    p = next(t for t in a[hit[0] :] if t[16] == 101)
    w = v[: 2 * p[0]] + new[2 * 12689 :]
    b = list(rows(run(w, seed=s)))
    death = next(t for t in b[p[0] :] if t[16] == 501)
    return w[: 2 * death[0]], death[:17]


def retreat(prefix, q):
    n, m = q
    v = bytearray(new[2 * 13103 : 2 * 13319])
    for i in range(n):
        v[2 * i] = v[2 * i] & 252 | 1
    for i in range(m):
        v[2 * (n + i)] = v[2 * (n + i)] & 252 | 2
    w = prefix + v + bytes(50)
    assert keyboard(w) == w
    return w


def test(q):
    s, n, m = q
    prefix = prefixes[s]
    w = retreat(prefix, (n, m))
    a = list(rows(run(w, seed=s)))
    k = len(prefix) // 2
    return [
        q,
        a[min(k + 60, len(a) - 1)][:12],
        next((t[:12] for t in a[k:] if t[1] == 85), None),
        a[-1][:12],
    ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = [
        r
        for r in json.loads(Path("wallendcheck.json").read_text())["seeds"]
        if len(r) == 6 and r[5][0]
    ]
    prefixes = {}
    with ThreadPoolExecutor(4) as pool:
        for r, (prefix, p) in zip(cases, pool.map(reach, [r[0] for r in cases])):
            assert p == r[5][0]
            prefixes[r[0]] = prefix
        out = list(pool.map(test, product(prefixes, range(15), range(6))))
    print(len(out), sum(bool(t[2]) for t in out), [t[0] for t in out if t[2]][:6])
    Path("wallreact.json").write_text(json.dumps(out) + "\n")
