import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from keymap import keyboard
from presschain import change, compact, link, rows, run

a = json.loads(Path("presschain-search.json").read_text())[-1]


def swap(q):
    n, i, j = q
    t = a[n][4]
    v = bytearray(link(change(a[n][2]), t))
    if n >= 5:
        v[2 * (t + i) + 1] |= 1
    v[2 * (t + j) + 1] |= 2
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    z = swap(q)
    e = next(rows(run(z, False)))
    return [-e[1], e[2], q, e[:17]]


if __name__ == "__main__":
    jobs = [
        (n, i, j)
        for n in (0, 5, 7)
        for i in (range(0, 120, 4) if n else [0])
        for j in (range(i + 2, i + 16) if n else range(120))
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("pressstock-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("pressstock.txt").write_text(compact(swap(out[0][2])))
