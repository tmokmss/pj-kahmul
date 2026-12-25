import os
from collections import Counter

from delaygate import Path, ThreadPoolExecutor, json, product, route, rows, run, skip
from run import encode

best = skip((10, 8820, 0))


def seed(s):
    return [next(rows(run(b, False, seed=s)))[:10] for b in (route, best)]


def probe(c):
    d, t, h = c
    b = skip((d, 8820, 0))
    for j in range(8897, 8914):
        for n in [2 * (j - d), 2 * (j - d) + 1]:
            b[n] = b[n] & 191 | 64 * (t <= j < t + h or j > t + h)
    return [c, next(rows(run(b, False)))[:10]]


def trace(b):
    a = list(rows(run(b)))
    return [
        next(
            r[:15]
            for r in a[8600:]
            if any(
                v.startswith("322," + str(x) + ",184,") and v.strip().endswith(",2")
                for v in r[-1].split("|")
            )
        )
        for x in [368, 336]
    ]


if __name__ == "__main__":
    assert best == encode(Path("delaygate.txt").read_text())
    assert [i for i in range(8897, 8914) if route[2 * i] & 64] == list(
        range(8900, 8909)
    ) + list(range(8910, 8914))
    with ThreadPoolExecutor(6) as pool:
        timing = list(
            pool.map(probe, product(range(8, 13), range(8898, 8903), range(7, 12)))
        )
        seeds = dict(zip(range(243001, 243065), pool.map(seed, range(243001, 243065))))
    print(
        Counter(p[2] for c, p in timing if p[1] == 91),
        Counter((a[1], b[1]) for a, b in seeds.values()),
    )
    os.environ["HAZARDS"] = "1"
    result = {"old": trace(route), "new": trace(best), "timing": timing, "seeds": seeds}
    print(result["old"], result["new"])
    Path("delaygatecheck.json").write_text(json.dumps(result) + "\n")
