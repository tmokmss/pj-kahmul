import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from orbitclimbjet import best, jet
from run import rows, run


def join(q):
    p, i, j = q
    return jet(p)[: 2 * i] + best[2 * j :] + bytes(80)


def test(q):
    v = join(q)
    assert keyboard(v) == v
    r = next(rows(run(v[:30652], False)))
    if r[16] < 400:
        return
    end = next(rows(run(v, False)))
    return [end[1] != 91, end[2], q, r[:17], end[:17]]


if __name__ == "__main__":
    pts = [t[2] for t in json.loads(Path("orbitclimbjet.json").read_text()) if not t[1]]
    jobs = list(product(pts, range(15309, 15318), range(15311, 15317)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not t[0] for t in out), out[:1])
    Path("orbitclimbjoin.json").write_text(json.dumps(out) + "\n")
