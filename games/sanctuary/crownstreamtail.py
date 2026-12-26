import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreamwalk import walk
from keymap import keyboard
from run import rows, run
from select_run import compact


def tail(q):
    p, n, d = q
    v = walk(p)
    return v[:32090] + bytes([160 | d, 144, 0, 0, 0, 8]) * n + v[32090 + 2 * n :]


def test(q):
    v = tail(q)
    r = next(rows(run(v, False)))
    if r[1] == 91:
        return [r[2], q[1], q, r[:17]]


if __name__ == "__main__":
    pts = [
        t[2] for t in json.loads(Path("crownstreamwalk.json").read_text()) if not t[0]
    ]
    jobs = list(product(pts, [3, 4, 6, 9], [0, 4, 8]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("crownstreamtail-search.json").write_text(json.dumps(out) + "\n")
    v = tail(out[0][2])
    assert keyboard(v) == v
    i = next(t[0] for t in rows(run(v)) if t[1] == 91)
    Path("crownstreamtail.txt").write_text(compact(v[: 2 * i]))
