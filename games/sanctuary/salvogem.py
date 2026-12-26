import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from salvohop import hop
from select_run import compact

best = hop((10, 3, 8237, 1))


def gem(q):
    i, d = q
    v = bytearray(best)
    v[2 * i] = (v[2 * i] & 115) | d
    v[2 * i + 1] = (v[2 * i + 1] & 127) | (d & 128)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = gem(q)
    r = next(rows(run(v[: 2 * 9400], False)))
    if r[11:15] != [10, 3, 0, 26]:
        return
    e = next(rows(run(v, False)))
    return [-e[1], e[2], q, r[:15], e[:17]]


if __name__ == "__main__":
    jobs = [
        (i, d)
        for i, d in product(
            [*range(8380, 8502), *range(8750, 8870), *range(9070, 9369)],
            [0, 128, 132, 136],
        )
        if best[2 * i] & 140 != d
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("salvogem-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("salvogem.txt").write_text(compact(gem(out[0][2])))
