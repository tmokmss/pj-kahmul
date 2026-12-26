import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from orbitclimbjoin import best, join
from run import rows, run

bases = [best, join(json.loads(Path("orbitclimbjoin.json").read_text())[0][2])]


def opening(q):
    route, left, lead, swap = q
    v = bases[route]
    i = 15961 + 3 * route - lead
    z = bytearray(v[: 2 * i])
    for k in range(15913, 15932):
        j = 2 * (k + route * 4)
        z[j] = (z[j] & 252) | (1 if k >= left else 2)
    for k in range(15943 + 4 * route, i):
        z[2 * k + 1] = (z[2 * k + 1] & 252) | (k == i - swap)
    return (
        bytes(z) + best[2 * 15961 : 2 * 15964] * lead + best[2 * 15961 :] + bytes(100)
    )


def test(q):
    v = opening(q)
    r = next(rows(run(v, False)))
    if r[1] == 91:
        return [r[2] - 3 * q[0], q, r[:17]]


if __name__ == "__main__":
    jobs = list(product([0, 1], range(15913, 15929), range(10), [1, 2, 3, 4, 6, 8]))
    assert keyboard(opening(jobs[0])) == opening(jobs[0])
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        [next((t for t in out if t[1][0] == r), None) for r in range(2)],
    )
    Path("orbitopening.json").write_text(json.dumps(out) + "\n")
