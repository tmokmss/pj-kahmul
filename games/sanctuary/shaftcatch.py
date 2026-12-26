import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownshort import candidate, rows, run
from keymap import keyboard
from run import encode

base = candidate(836352)


def catch(q):
    shot, right, jump, n = q
    z = bytearray(base[: 2 * 756])
    for i in range(756, jump):
        z += encode(
            ("l" if i < right else "r")
            + ("dsb" if i == shot else "q" if i == shot + 1 else "")
        )
    z += base[2 * 776 : 2 * 779] + encode("rjo") * n + base[2 * 784 :]
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = catch(q)
    saved = (len(base) - len(z)) // 2
    e = next(rows(run(z[: 2 * (800 - saved)], False)))
    if e[7] != 50 or e[11:14] != [10, 1, 15] or e[4] != 432 * 512:
        return
    return [-saved, q, e[:15], e[19]]


if __name__ == "__main__":
    assert catch((762, 768, 776, 5)) == base
    jobs = [
        q
        for q in product(range(756, 768), range(762, 773), range(770, 777), range(2, 7))
        if q[2] + q[3] < 781
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1], next(rows(run(base[:1600], False)))[:15])
    Path("shaftcatch-search.json").write_text(json.dumps(out) + "\n")
