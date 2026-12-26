from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product

from run import rows
from xpfield import Path, early, json, run

a = list(rows(run.run(early[: 2 * 6588])))
indices = [i for i in range(2016, 6587) if a[i + 1][2] > a[i][2]]


def attack(c):
    j, n, w = c
    v = bytearray(early[: 2 * 6588])
    if w:
        v[indices[j - 1] * 2 + 1] |= 1
        v[indices[j + n] * 2 + 1] |= 2
    for i in indices[j : j + n : 2]:
        v[2 * i] |= 128
        v[2 * i + 1] |= 128
    return v


def test(c):
    v = attack(c)
    p = next(rows(run.run(v, False)))
    probe = []
    if c[2]:
        probe = next(rows(run.run(v[: 2 * indices[c[0] + c[1]]], False)))[11:14]
    return [c, p[1:8], p[11:14], p[19], probe]


if __name__ == "__main__":
    jobs = [
        (j, n, w)
        for j, (n, w) in product(range(1, len(indices)), [(1, 0), (16, 0), (16, 1)])
        if j + n < len(indices)
    ]
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(test, jobs))
    print(
        len(out),
        Counter((p[0], w[0], w[1], w[2]) for _, p, w, g, _ in out).most_common(15),
    )
    print(Counter(g for _, p, w, g, _ in out if p[0] == 82))
    good = [x for x in out if x[1][0] == 82 and x[2] != [1, 1, 0]]
    print(Counter(tuple(x[4]) for x in out))
    probes = [x for x in out if x[4] and x[4] != [12, 1, 0]]
    Path("xpflight-search.json").write_text(
        json.dumps(
            {
                "trials": len(out),
                "reached": sum(x[1][0] == 82 for x in out),
                "changed": good,
                "seeds": dict(Counter(x[3] for x in out)),
                "other_weapon": probes,
            }
        )
        + "\n"
    )
