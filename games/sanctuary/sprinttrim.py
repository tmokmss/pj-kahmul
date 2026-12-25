import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import rows, run
from select_run import compact
from sprintgate import approach, base, patterns


def trim(c):
    z, i, l, k = c
    b = bytearray(approach(z))
    for t in range(i, i + l):
        b[2 * (7872 + t)] = b[2 * (7872 + t)] & 252 | k
    return b


def finish(c, t, x):
    b = trim(c)[: 2 * (7873 + t)] + base[15984:]
    for j, k in enumerate(patterns[x]):
        p = 2 * (8982 + t - 119 + j)
        b[p] = k | (b[p] & 128)
    return b


def test(c):
    b = trim(c)
    a = next(rows(run(b, False)))
    t = a[2] - 4470
    if "500," in a[-1][:30] and t < 114 and a[3] in patterns:
        v = finish(c, t, a[3])
        r = next(rows(run(v, False)))
        return -r[1], r[2], c, t, a[3]


if __name__ == "__main__":
    zs = [
        z
        for t, x, z in json.loads(Path(".local/sprintgate").read_text())[0]
        if t <= 111 and x > 185000 and z[2] == 50
    ]
    cases = [
        (z, i, l, k)
        for z in zs
        for i in [*range(5), *range(54, 70)]
        for l in range(1, 4)
        for k in [0, 1]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3])
    Path(".local/sprinttrim").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        Path("sprinttrim.txt").write_text(compact(finish(*out[0][2:])))
