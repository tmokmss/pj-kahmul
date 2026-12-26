import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from eyelinger import change, winner
from keymap import keyboard
from run import rows, run
from select_run import compact

b = change((14484, 16, 1, 11))


def alter(q):
    i, n = q
    z = bytearray(b)
    for k in range(i + 24, i + 24 + n):
        z[2 * k] &= 127
        z[2 * k + 1] &= 127
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    r = next(rows(run(alter(q), False)))
    return [-r[1], r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = [
        (i, n)
        for i in range(14504, 14742)
        if winner[2 * i] & 128
        for n in (1, 4, 8, 12, 16, 24)
    ]
    with ThreadPoolExecutor(2) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(x[0] == -91 for x in out), out[:1])
    Path("eyealign-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("eyealign.txt").write_text(compact(alter(out[0][2])))
