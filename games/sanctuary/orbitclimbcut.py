import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from orbitthornfire import fire
from run import rows, run


def climb(q):
    pos, n, left, rise, release, swap = q
    z = bytearray(fire((pos, n, 6, swap, 0)))
    for k in range(15142, 15196):
        i = 2 * (k - n)
        z[i] = (z[i] & 188) | (2 if k < left else 1 if k < rise else 0)
        for h in (i, i + 1):
            z[h] = (z[h] & 191) | 64 * (rise <= k < release)
    return bytes(z)


def test(q):
    z = climb(q)
    r = next(rows(run(z[: 2 * (15206 - q[1])], False)))
    if r[7] < 14 or r[4] > 100 * 512:
        return
    hp = [
        max(0, int(k) - 899) for k in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21\b", r[-1])
    ]
    return [sum(hp), -r[7], q, r[:19], hp]


if __name__ == "__main__":
    pts = {}
    for t, d, p, r in json.loads(Path("orbitthorn.json").read_text()):
        if not d:
            pts.setdefault(15142 - t, p)
    jobs = [
        (p, n, *c)
        for n, p in pts.items()
        for c in product(
            range(15142, 15153), range(15154, 15167), [15191, 15193, 15195], [3, 6]
        )
    ]
    assert keyboard(climb(jobs[0])) == climb(jobs[0])
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("orbitclimbcut.json").write_text(json.dumps(out) + "\n")
