import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownpause import keyboard, rows, run, v
from run import encode


def burst(q):
    start, length, mask = q
    b = bytearray(v[: 2 * start])
    for i in range(start, start + length):
        if mask & (1 << (i % 4)):
            b += keyboard(bytes([v[2 * i] | 160, v[2 * i + 1]])) + keyboard(
                encode(". e")
            )
        else:
            b += v[2 * i : 2 * i + 2]
    return bytes(b) + v[2 * (start + length) :]


def test(q):
    z = burst(q)
    n = (len(z) - len(v)) // 2
    r = next(rows(run(z[: 2 * (13920 + n)], False)))
    if r[-1].startswith("WaitTicks(900,"):
        t = r[2] + int(r[-1].split(",")[2].split(")")[0]) - 299
        if t < 4147 and r[7] == 21:
            return [t, q, r[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            range(13804, 13884, 4), range(4, 49, 4), [1, 2, 4, 8, 5, 10, 15]
        )
        if q[0] + q[1] <= 13884
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("crownburst-search.json").write_text(json.dumps(out) + "\n")
