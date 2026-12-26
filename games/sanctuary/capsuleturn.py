import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from select_run import compact

base = encode(Path("shaftcross.txt").read_text())


def turn(q):
    f, t, j, h, d = q
    z = bytearray(base[: 2 * t])
    for i in (803, f):
        for k in (0, 1):
            z[2 * i + k] = (z[2 * i + k] & 127) | 128 * (i == f)
    z += keyboard(
        encode("lj") * j
        + encode("l")
        + encode("lj") * h
        + encode("l") * d
        + encode("dj")
    )
    return bytes(z) + base[2 * 816 :]


def test(q):
    z = turn(q)
    diff = (len(z) - len(base)) // 2
    r = next(rows(run(z[: 2 * (840 + diff)], False)))
    if r[4] < 469 * 512 or r[7] != 50 or r[11:14] != [10, 2, 1]:
        return
    b = next(rows(run(z, False)))
    return [-b[1], b[2], q, r[:15], b[:15]]


if __name__ == "__main__":
    assert turn((803, 808, 1, 1, 4)) == base
    jobs = [
        q
        for q in product(
            range(797, 806), range(804, 810), range(1, 4), range(1, 5), range(1, 7)
        )
        if q[0] < q[1] and q[1] + sum(q[2:]) < 814
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("capsuleturn-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        v = turn(out[0][2])
        assert keyboard(v) == v
        Path("capsuleturn.txt").write_text(compact(v))
