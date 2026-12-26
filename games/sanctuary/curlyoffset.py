import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import encode, rows, run

v = encode(Path("orbitshift.txt").read_text())
a = list(rows(run(v[: 2 * 14747])))


def change(q):
    i, k = q
    b = bytearray(v)
    b[2 * i] = b[2 * i] & 243 | k
    return bytes(b)


def test(q):
    b = change(q)
    r = next(rows(run(b[: 2 * 14745], False)))
    if r[16] != 400:
        return
    t = list(rows(run(b[: 2 * 14746]).split("@ 14540 ", 1)[1]))
    p = next(x for x in t if x[16] == 400)
    if not all(x[3:10] == a[x[0]][3:10] for x in t if x[0] <= p[0]):
        return
    return [p[0], q, p[:19]]


if __name__ == "__main__":
    jobs = [
        (i, k)
        for i in range(14560, 14741)
        for k in (0, 4, 8)
        if not v[2 * i] & 128 and v[2 * i + 2] & 128 and v[2 * i] & 12 != k
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("curlyoffset-search.json").write_text(json.dumps(out) + "\n")
