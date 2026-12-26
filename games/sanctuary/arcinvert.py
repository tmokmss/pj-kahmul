import json
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path

from breachjump import base
from run import rows, run
from select_run import compact


def aim(q):
    v = bytearray(base)
    for i in q:
        v[2 * i] ^= 12
    return bytes(v)


def test(q):
    v = aim(q)
    r = next(rows(run(v[:22730], False)))
    if r[15] or r[7] != 24:
        return
    a = list(rows(run(v[:22734]).split("@ 11320 ", 1)[1]))
    t = next(s for s in a if s[16] == 501)
    w = v[: 2 * t[0]] + base[22734:]
    e = next(rows(run(w, False)))
    return [-e[1], e[2], q, t[:17], e[:17]]


if __name__ == "__main__":
    a = list(rows(run(base[:22730])))
    indices = [
        i
        for i in range(10975, 11365)
        if base[2 * i] & 140 in (132, 136) and a[i + 1][2] > a[i][2]
    ]
    jobs = [q for k in (1, 2) for q in combinations(indices, k)]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("arcinvert.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 5816:
        _, _, q, t, e = out[0]
        w = aim(q)[: 2 * t[0]] + base[22734:]
        Path("arcinvert.txt").write_text(compact(w))
