import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreamshot import shot
from run import rows, run


def stop(q):
    i, d, end, phase = q
    z = bytearray(shot((44, i, d)))
    for k in range(14216, 14257):
        z[2 * k + 1] = (z[2 * k + 1] & 252) | 2 * (k == end)
        if k > end and phase < 2:
            f = 128 * (k % 2 == phase)
            z[2 * k] = (z[2 * k] & 127) | f
            z[2 * k + 1] = (z[2 * k + 1] & 127) | f
    return bytes(z)


def test(q):
    v = stop(q)
    r = next(rows(run(v[:28606], False)))
    m = re.search(r"WaitTicks\(900, 40, (\d+)\)", r[-1])
    if not m or r[7] != 21 or r[11] != 10:
        return
    return [int(m[1]) - 297, -r[14], q, r[:17]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(14191, 14212, 2), [0, 128, 132, 136], range(14219, 14236), [0, 1, 2]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        sum(t[1] <= -27 for t in out),
        out[:1],
        next((t for t in out if t[1] <= -27), None),
    )
    Path("crownstreamstop.json").write_text(json.dumps(out) + "\n")
