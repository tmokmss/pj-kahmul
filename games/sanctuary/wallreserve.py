from itertools import combinations, pairwise

from wallafter import Path, ThreadPoolExecutor, after, json, keyboard, new, rows, run

base = (
    after((13021, 0, 13168, 13208, 13231))[: 2 * 13282] + new[2 * 13319 :] + bytes(160)
)


def reserve(q):
    v = bytearray(base)
    for i in q:
        v[2 * i] &= 127
        v[2 * i + 1] &= 127
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    r = next(rows(run(reserve(q), False)))
    return [-r[1], r[2], q, r[:17]]


if __name__ == "__main__":
    a = list(rows(run(base)))
    shots = [
        p[0]
        for p, r in pairwise(a)
        if p[1] == 87 and p[0] < 17700 and p[11] == r[11] == 10 and p[14] > r[14]
    ]
    jobs = [q for n in range(3) for q in combinations(shots, n)]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("wallreserve.json").write_text(json.dumps(out) + "\n")
