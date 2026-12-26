import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurtbrake import base
from run import rows, run


def shot(q):
    i, d = q
    v = bytearray(base)
    v[2 * i] = (v[2 * i] & 115) | d
    v[2 * i + 1] = (v[2 * i + 1] & 127) | (d & 128)
    return bytes(v)


def test(q):
    r = next(rows(run(shot(q), False)))
    if r[11] != 10 or r[2] != 2582 or "322,864,184,966,2" not in r[-1]:
        return
    return [-r[12], -r[13], q, r[:15]]


if __name__ == "__main__":
    valid = [
        r[0]
        for r in rows(run(base))
        if 8680 <= r[0] < 9336
        and r[22] == 3
        and r[-1].startswith("Ended")
        and not base[2 * r[0]] & 32
    ]
    jobs = [
        q for q in product(valid, [0, 128, 132, 136]) if base[2 * q[0]] & 140 != q[1]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -3 for t in out), out[:1])
    Path("mesahurtshot.json").write_text(json.dumps(out) + "\n")
