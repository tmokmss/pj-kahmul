import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from orbitanchor import anchor
from run import rows, run


def thorn(q):
    pos, n = q
    v = bytearray(anchor(pos))
    for i in range(14658, 14658 + n):
        v[i * 2] &= 252
    return bytes(v)


def test(q):
    z = thorn(q)
    r = next(rows(run(z[:30276], False)))
    if r[16] != 312 or r[7] < 21:
        return
    s = next(t for t in rows(run(z[:30278]).split("@ 15125 ", 1)[1]) if t[16] == 312)
    return [s[0], abs(s[3] - 37888), q, s[:19]]


if __name__ == "__main__":
    pos = {
        t[1]: t[2]
        for t in json.loads(Path("orbitanchor.json").read_text())
        if t[0] <= 4
    }
    jobs = [(p, i) for p in pos.values() for i in range(1, 9)]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("orbitthorn.json").write_text(json.dumps(out) + "\n")
