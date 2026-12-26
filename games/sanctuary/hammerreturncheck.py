from collections import Counter

from hammerhang import (
    Path,
    ThreadPoolExecutor,
    base,
    floatshot,
    hang,
    json,
    keyboard,
    product,
    rows,
    run,
)
from run import encode

selected = [
    base,
    encode(Path("hammerfloat.txt").read_text()),
    encode(Path("hammerreturn.txt").read_text()),
]


def timed(c):
    u, i, j, k = c
    if u == 1:
        v = floatshot((10286 + i, 10300 + j, 10302 + k, 46))[:21276]
    else:
        v = hang((10285 + i, 10308 + j, 10310 + k, 3))[:21272]
        v[21249] &= 254
        v[21261] &= 253
        v[21269] &= 254
    return v + base[20858:]


def test(c):
    v = timed(c)
    assert keyboard(v) == v
    return [c, next(rows(run(v, False)))[:15]]


def seed(s):
    return [next(rows(run(v, False, seed=s)))[:15] for v in selected]


if __name__ == "__main__":
    for u in [1, 2]:
        assert timed((u, 0, 0, 0)) == selected[u]
    jobs = [
        (u, i, j, k)
        for u, i, j, k in product([1, 2], range(-2, 3), range(-2, 3), range(-2, 3))
        if j < k + 2
    ]
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, jobs))
        seeds = dict(zip(range(255001, 255065), pool.map(seed, range(255001, 255065))))
    for u in [1, 2]:
        print(
            u,
            Counter((r[1], r[2] if r[1] == 91 else None) for c, r in out if c[0] == u),
        )
    print(Counter(tuple(r[1] for r in z) for z in seeds.values()))
    Path("hammerreturncheck.json").write_text(
        json.dumps({"timing": out, "seeds": seeds}) + "\n"
    )
