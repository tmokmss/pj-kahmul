import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurtchain import best, chain
from run import rows, run

sources = [best] + [
    chain(t[2])
    for t in json.loads(Path("mesahurtchain.json").read_text())
    if t[0] < 9999
]


def leave(q):
    p, n = q
    v = sources[p]
    k = 9828 if p else 9607
    return v[: 2 * k] + v[2 * (k + n) :] + bytes(80)


def test(q):
    v = leave(q)
    r = next(rows(run(v[: 2 * (10230 if q[0] else 10009)], False)))
    if not r[7] or r[3] > 640 * 512:
        return
    a = list(rows(run(v).split("@ 9300 ", 1)[1]))
    passed = next(r for r in a if r[3] <= 640 * 512)
    return [passed[2], -passed[7], q, passed[:15], a[-1][:17]]


if __name__ == "__main__":
    jobs = list(product(range(len(sources)), range(-6, 15)))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        sum(t[-1][1] == 91 for t in out),
        out[:1],
        next((t for t in out if t[2][0]), None),
    )
    Path("mesahurtexit.json").write_text(json.dumps(out) + "\n")
