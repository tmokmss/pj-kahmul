import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from orbitthorn import thorn
from run import rows, run


def fire(q):
    pos, n, pre, after, phase = q
    z = bytearray(thorn(pos))
    start = 15142 - n
    z[2 * 15131 + 1] &= 252
    z[2 * 15145 + 1] &= 252
    z[2 * (start - pre) + 1] |= 1
    for i in range(15126, 15145):
        f = 128 * (i % 2 == phase)
        z[2 * i] = (z[2 * i] & 127) | f
        z[2 * i + 1] = (z[2 * i + 1] & 127) | f
    v = z[: 2 * start] + z[2 * 15142 :]
    v[2 * (start + after) + 1] |= 2
    return bytes(v)


def test(q):
    v = fire(q)
    r = next(rows(run(v[: 2 * (15319 - q[1])], False)))
    if not r[7]:
        return
    hp = [
        max(0, int(n) - 899) for n in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21\b", r[-1])
    ]
    return [-r[16], sum(hp), -r[7], q, r[:17], hp]


if __name__ == "__main__":
    jobs = [
        (q, 15142 - i, pre, after, phase)
        for i, d, q, _ in json.loads(Path("orbitthorn.json").read_text())
        if not d
        for pre, after, phase in product(range(2, 11), range(1, 6), [0, 1])
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("orbitthornfire.json").write_text(json.dumps(out) + "\n")
