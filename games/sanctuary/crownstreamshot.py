import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from crownstream import stream
from run import rows, run


def shot(q):
    n, i, d = q
    z = bytearray(stream((14198, n, 0, 0)))
    z[2 * i] = (z[2 * i] & 115) | d
    z[2 * i + 1] = (z[2 * i + 1] & 127) | (d & 128)
    return bytes(z)


def test(q):
    v = shot(q)
    r = next(rows(run(v[:28606], False)))
    m = re.search(r"WaitTicks\(900, 40, (\d+)\)", r[-1])
    if not m or r[7] != 21 or int(m[1]) >= 297:
        return
    return [int(m[1]) - 296, -r[14], q, r[:17]]


if __name__ == "__main__":
    jobs = [
        (n, i, d)
        for n in range(36, 57, 4)
        for i in range(14189, 14299)
        for d in [0, 128, 132, 136]
        if stream((14198, n, 0, 0))[2 * i] & 128
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[1] <= -27 for t in out), out[:1])
    Path("crownstreamshot.json").write_text(json.dumps(out) + "\n")
