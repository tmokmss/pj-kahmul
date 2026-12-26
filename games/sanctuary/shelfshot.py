from ledgearcshot import os, re, shoot
from shelfreach import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    reach,
    rows,
    run,
)


def shot(q):
    d, j, lift, turn, fire = q
    w = prefix[d, j] + shoot((lift, turn, fire, 0))[2 * 8915 :]
    assert keyboard(w) == w
    return w


def test(q):
    v = shot(q)
    a = rows(run(v[: 2 * 9206]).split("@ 8955 ", 1)[1])
    p = next((r for r in a if re.search(r"\|322,1648,56,\d+,2\b", r[-1])), None)
    if p:
        return [p[2], q, p[:15], next(rows(run(v, False)))[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    prefix = {
        (d, j): reach((d, j))[: 2 * 8915]
        for (d, j), p, r in json.loads(Path("shelfreach.json").read_text())
        if p[10] & 8 and r[5] < -1400
    }
    jobs = [
        (*q, l, t, f)
        for q, l, t, f in product(
            prefix, range(8920, 8927), range(8936, 8943), range(8936, 8941)
        )
        if abs(t - f) <= 2
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("shelfshot.json").write_text(json.dumps(out) + "\n")
