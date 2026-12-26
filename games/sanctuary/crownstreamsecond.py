import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreamshot import shot
from run import rows, run

bases = {18: shot((44, 14195, 128)), 13: shot((36, 14195, 0))}


def second(q):
    n, a, b = q
    z = bytearray(bases[n])
    for i in [14814, 14876, 14886, 14887]:
        z[2 * i + 1] &= 252
    z[2 * a + 1] |= 1
    z[2 * b + 1] |= 2
    for i in range(14885, 14902):
        z[2 * i] = (1 if i % 4 == 2 else 2) | 128 * (i % 2 == 0)
        z[2 * i + 1] = 128 * (i % 2 == 0)
    return bytes(z[: 2 * 14640] + z[2 * (14640 + n) :])


def test(q):
    n = q[0]
    z = second(q)
    end = 14902 - n
    r = next(rows(run(z[: 2 * end], False)))
    if r[16] != 222:
        return
    a = list(rows(run(z[: 2 * end]).split("@ 14760 ", 1)[1]))
    hit = next(t for t in a if t[16] == 222)
    ammo = next(t[14] for t in reversed(a) if t[11] == 10)
    return [hit[2], -ammo, q, hit[:19]]


if __name__ == "__main__":
    jobs = list(product([18, 13], range(14806, 14840, 2), range(14850, 14883, 2)))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1], next((t for t in out if t[1] <= -10), None))
    Path("crownstreamsecond.json").write_text(json.dumps(out) + "\n")
