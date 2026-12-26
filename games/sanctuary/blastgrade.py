import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastdrift import fly
from run import encode, rows, run


def landing(row):
    _, q, _ = row
    v = fly(q)
    a = rows(run(v + encode("d35")).split("@ 7970 ", 1)[1])
    r = next(p for p in a if p[0] >= len(v) // 2 and p[10] & 8)
    return [r[2], r[3], q, r[:15]]


def volley(c):
    q, land, delay, boost = c
    v = bytearray(fly(q))
    for i in range(len(v) // 2, land + 29):
        x = (
            8
            + 64 * (i in (land, land + boost))
            + 128 * (i >= land - delay and (i - land + delay) % 2 == 0)
        )
        v += bytes((x, x & 192))
    return bytes(v)


def test(c):
    v = volley(c)
    r = next(rows(run(v + encode("rp rsb r rsb r"), False)))
    m = re.search(r"\|322,1584,200,(\d+),(\d+)", r[-1])
    if m and m[2] == "2" and r[7] == 18:
        return [r[2], c, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    data = json.loads(Path("blastdrift-search.json").read_text())
    unique = {}
    for x, q, r in data:
        unique.setdefault((x, q[0], q[1], q[2]), [x, q, r])
    with ThreadPoolExecutor(5) as pool:
        landed = sorted(pool.map(landing, unique.values()))
        print(len(landed), landed[:1], flush=True)
        starts = {}
        for t, x, q, r in landed:
            if t < 2098:
                starts.setdefault((x, t), (q, r[0]))
        jobs = [
            (q, i, d, b)
            for q, i in starts.values()
            for d, b in product([7, 8, 9, 10], [3, 10, 14, 15, 16])
        ]
        print(len(jobs), flush=True)
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), out[:1])
    Path("blastgrade-search.json").write_text(json.dumps([landed, out]) + "\n")
