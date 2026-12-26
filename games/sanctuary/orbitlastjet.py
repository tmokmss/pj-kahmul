import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from orbitcool import cool
from orbitjet import candidates, jet
from run import rows, run

start = cool((14886, 1, -2))


def last(q):
    return start[:30590] + jet(q)[30590:]


def test(q):
    v = last(q)
    r = next(rows(run(v[:30640], False)))
    if r[16] < 400:
        return
    a = next(r for r in rows(run(v[:30642]).split("@ 15308 ", 1)[1]) if r[16] == 400)
    w = v[: 2 * a[0]] + v[30638:] + bytes(80)
    e = next(rows(run(w, False)))
    return [a[2], q, a[:17], e[:17]]


if __name__ == "__main__":
    jobs = candidates()
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("orbitlastjet.json").write_text(json.dumps(out) + "\n")
