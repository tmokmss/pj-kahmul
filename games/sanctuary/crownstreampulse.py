import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreamstop import stop
from keymap import keyboard
from run import rows, run


def pulse(q):
    d, end, start, n, mask = q
    v = stop((14195, d, end, 1))
    z = bytearray(v[: 2 * start])
    for i in range(start, start + n):
        a, b = v[2 * i : 2 * i + 2]
        if mask & (1 << (i % 4)):
            z.extend((a | 160, b | 144, 0, 0, 0, 8))
        else:
            z.extend((a, b))
    return bytes(z) + v[2 * (start + n) :]


def test(q):
    v = pulse(q)
    i = 14303 + (len(v) // 2 - 16257)
    r = next(rows(run(v[: 2 * i], False)))
    m = re.search(r"WaitTicks\(900, 40, (\d+)\)", r[-1])
    if not m or r[7] != 21 or r[11] != 10 or r[14] < 27 or r[2] != 4121:
        return
    return [int(m[1]) - 297, -r[14], q, r[:17]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            [0, 128],
            [14229, 14230],
            range(14231, 14255, 2),
            [4, 8, 12, 16, 20, 24],
            range(1, 16),
        )
        if q[2] + q[3] <= 14257
    ]
    assert keyboard(pulse(jobs[0])) == pulse(jobs[0])
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("crownstreampulse.json").write_text(json.dumps(out) + "\n")
