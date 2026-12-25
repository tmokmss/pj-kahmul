import os

from slopeblastjump import (
    Path,
    ThreadPoolExecutor,
    best,
    json,
    jump,
    keyboard,
    rows,
    run,
)


def splice(case):
    ground, _, c, _ = case
    b = bytearray(jump(c)[: 2 * ground])
    for t in range(ground - 10, ground, 2):
        b[2 * t] |= 136
    return keyboard(b) + best[2 * 7462 :]


def test(case):
    v = splice(case)
    g = case[0]
    a = next(rows(run(v[: 2 * (g + 36)], False)))
    if "322,1584,200,968,2" not in a[-1]:
        return
    r = next(rows(run(v, False)))
    return [-r[1], r[2], case, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = {}
    for a in json.loads(Path("slopeblastjump-search.json").read_text()):
        if a[0] < 7462:
            jobs.setdefault(tuple(a[:2]), a)
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs.values())))
    print(len(jobs), len(out), out[:2])
    Path("slopeblastfire-search.json").write_text(json.dumps(out) + "\n")
