import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from select_run import compact
from wingeyes import b, t
from winglift import lift

base = lift((406, 415, 402, 415), b, t)


def final(q):
    right, j, k, l = q
    z = bytearray(base)
    for i in range(675, 715):
        z[2 * (t + i)] = 2 * (i < right)
    for i in range(998, 1068):
        a = 2 * (t + i)
        x = z[a]
        if i <= 1030:
            x = (x & 191) | 64 * (i >= j)
        if 1037 <= i < 1068:
            x = (x & 252) | int(i >= k)
        if i >= 1062:
            x = (x & 191) | 64 * (i < l)
        z[a] = x
        z[a + 1] = (z[a + 1] & 191) | (x & 64)
    return bytes(z[: 2 * (t + 740)] + bytes(6) + z[2 * (t + 740) :])


def test(q):
    z = final(q)
    r = next(rows(run(z, False)))
    if r[1] == 91 or r[2] >= 5870 and r[15] < 700:
        return [-r[1], r[2] if r[1] == 91 else r[15], q, r[:19]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(686, 710),
            range(1005, 1014),
            [1040, 1042, 1044, 1046],
            [1065, 1067, 1068],
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("wingfinal-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        z = final(out[0][2])
        assert keyboard(z) == z
        Path("wingfinal.txt").write_text(compact(z))
