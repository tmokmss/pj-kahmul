from itertools import product

from coverexit import (
    Path,
    ThreadPoolExecutor,
    json,
    os,
    rows,
    run,
)
from exitfuse import fire
from exitwall import wall
from select_run import compact

early = [q for lvl, q, *_ in json.loads(Path("exitfuse.json").read_text()) if lvl == -3]
prefix = [fire(q)[: 2 * 11090] for q in early]


def pair(q):
    k, lead, n, t = q
    return prefix[k] + wall((56, lead, n, t))[2 * 11090 :]


def test(q):
    v = pair(q)
    off = 3 - q[1]
    r = next(rows(run(v[: 2 * (11646 + off)], False)))
    if r[7] < 25 or r[3] > 680 * 512:
        return
    z = next(rows(run(v, False)))
    return [z[1] != 91, z[2], q, r[:17], z[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(len(early)), range(4, 9), range(3), [12384]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not r[0] for r in out), out[:1])
    Path("exitpair.json").write_text(json.dumps(out) + "\n")
    for name, lead, start in [("exitfour", 4, 12384), ("exitfast", 5, 12385)]:
        v = pair((0, lead, 0, start))
        r = next(rows(run(v, False)))
        assert r[1:3] == [91, 5773 - lead]
        Path(name + ".txt").write_text(compact(v[: 2 * r[0]]))
