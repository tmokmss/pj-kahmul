import json
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from stockphase import connect


def hit(c):
    z, t, h = c
    b = connect(z[-1], z[1])
    for i in range(z[1] + t, z[1] + t + h):
        b[2 * i] &= 127
    return b


def test(c):
    b = hit(c)
    t = c[0][1]
    a = next(rows(run(b[: 2 * (t + 270)], False)))
    if a[7] == 20 and a[9] == 112:
        r = next(rows(run(b[: 2 * (t + 472)], False)))
        hp = sum(
            max(0, int(x) - 899) for x in re.findall(r"\|342,\d+,\d+,(\d+),", r[-1])
        )
        return hp, r[16], r[7], r[12], a[3], a[4], c


if __name__ == "__main__":
    a = json.loads(Path(".local/stockphase").read_text())
    opts = list(
        {
            (z[1], z[4]): z for z in a if z[2] <= -11 and z[1] in [9838, 9841, 9843]
        }.values()
    )
    cases = list(product(opts, range(2, 241, 5), [4, 8, 15, 27, 45, 70, 102]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[1] for z in out), out[:1])
    Path(".local/stockhit").write_text(json.dumps(out))
