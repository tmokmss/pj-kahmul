import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesaretreat import offset, paths
from run import rows, run
from select_run import compact


def pause(q):
    n, wait, advance = q
    z = paths[n]
    a = 2 * (9239 + offset - 8)
    b = 2 * (9360 + offset - 8)
    v = z[:a] + bytes([1, 0]) * wait + z[a:b] + z[b + 2 * (wait + advance - 8) :]
    assert keyboard(v) == v
    return v


def test(q):
    z = pause(q)
    t = next(rows(run(z[: 2 * (9390 + offset - q[2])], False)))
    if t[7] != 47 or t[3] != 475903:
        return
    r = next(rows(run(z, False)))
    return [-r[1], r[2], q, r[:15]]


if __name__ == "__main__":
    jobs = list(product(range(len(paths)), range(1, 36), [5]))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("mesapause-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("mesapause.txt").write_text(compact(pause(out[0][2])))
