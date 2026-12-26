import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from select_run import compact

base = encode(Path("eyeproof.txt").read_text())


def move(q):
    start, end, d, boost = q
    z = bytearray(base)
    for i in range(start, end):
        z[2 * i] = (z[2 * i] & 252) | d
    for i in range(14793, 14804):
        for k in (2 * i, 2 * i + 1):
            z[k] = (z[k] & 191) | 64 * (i >= boost)
    assert z == keyboard(z)
    return bytes(z)


def test(q):
    z = move(q)
    t = next(rows(run(z[:29640], False)))
    if t[7] != 18:
        return
    r = next(rows(run(z, False)))
    return [-r[1], r[2], q, t[:15], r[:17]]


if __name__ == "__main__":
    assert move((14798, 14798, 0, 14798)) == base
    jobs = [
        (i, i + n, d, j)
        for i, n, d, j in product(
            range(14783, 14802, 2), [1, 3, 5, 8], (0, 1, 2), range(14794, 14803)
        )
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("eyeascent-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("eyeascent.txt").write_text(compact(move(out[0][2])))
