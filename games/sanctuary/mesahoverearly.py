import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahovercheck import new
from run import rows, run


def early(q):
    v = bytearray(new)
    for i, d in q:
        v[2 * i] = (v[2 * i] & 115) | d
        v[2 * i + 1] = (v[2 * i + 1] & 127) | (d & 128)
    return bytes(v)


def test(q):
    r = next(rows(run(early(q)[: 2 * 11571], False)))
    if r[2] != 3417 or r[7] != 22 or r[11] != 12:
        return
    return [r[15], q, r[:17]]


if __name__ == "__main__":
    jobs = [
        (r[0], d)
        for r, d in product(list(rows(run(new)))[11180:11494], [0, 128, 132, 136])
        if r[22] == 3 and r[-1].startswith("Ended") and new[2 * r[0]] & 140 != d
    ]
    out = []
    beam = [()]
    with ThreadPoolExecutor(3) as pool:
        for _ in range(3):
            batch = [
                q + (p,) for q, p in product(beam, jobs) if all(i != p[0] for i, d in q)
            ]
            a = sorted(filter(None, pool.map(test, batch)))
            print(len(batch), len(a), a[:1], flush=True)
            out.extend(a)
            if a[0][0] == 0:
                break
            beam = [t[1] for t in a[:3]]
    Path("mesahoverearly.json").write_text(json.dumps(sorted(out)) + "\n")
