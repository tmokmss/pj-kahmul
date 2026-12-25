import json
import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from risegate import base, rise
from risejoin import join
from run import rows, run
from select_run import compact


def measure(c):
    if isinstance(c, int):
        r = next(rows(run(b[:10968], False, seed=c)))
    else:
        x, y, z = c
        a = rise((5424 + x, 7 + y, 8 - x - y))
        a[10882:] = b[10882:]
        a[10878] &= 127
        a[2 * (5439 + z)] |= 128
        if c == (0, 0, 0):
            assert a == b
        r = next(rows(run(a[:10968], False)))
    return c, r[:9], re.findall(r"\|322,368,184,(\d+),(\d+)", r[-1])


def record(a):
    out = []
    for r in rows(run(a[:11726])):
        if r[0] < 5440:
            continue
        if (
            r[0] in [5440, 5484, 5862]
            or "Running(901, 0)" in r[-1]
            or (out[-1][-1][0][1] == "1" and re.search(r"\|322,368,184,\d+,2", r[-1]))
        ):
            out.append(
                [*r[:5], r[14], re.findall(r"\|322,3\d\d,184,(\d+),(\d+)", r[-1])]
            )
    return out


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    z = json.loads(Path(".local/risejump").read_text())[0]
    b = join((z, 34, 25, 1))
    control = b.copy()
    control[10878] &= 127
    with ThreadPoolExecutor(6) as pool:
        timing = list(pool.map(measure, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(measure, range(172001, 172129)))
    data = {
        "original": record(base),
        "rise": record(b),
        "control": record(control),
        "timing": timing,
        "seeds": seeds,
    }
    print(
        data["rise"],
        data["control"],
        Counter(str(z[-1]) for z in timing),
        Counter(z[1][1] for z in seeds),
    )
    Path("risecheck.json").write_text(json.dumps(data) + "\n")
    Path("risecheck.txt").write_text(compact(b[:11726]))
