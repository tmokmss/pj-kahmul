import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from salvojump import jump
from select_run import compact


def wall(q):
    n, d, i, kind = q
    v = bytearray(jump((n, d, 8273, 8275)))
    for k in range(i, 8298 if kind else i + 1):
        for j in [2 * k, 2 * k + 1]:
            v[j] = v[j] ^ 128 if kind else v[j] & 127
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = wall(q)
    r = next(rows(run(v[: 2 * 8494], False)))
    if r[3] != 817456 or r[7] != 1:
        return
    e = next(rows(run(v, False)))
    return [-e[1], e[2], q, r[:15], e[:17]]


if __name__ == "__main__":
    jobs = list(product([10, 12, 14], [3, 4, 5, 6], range(8242, 8298, 2), [0, 1]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("salvowall.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("salvowall.txt").write_text(compact(wall(out[0][2])))
