import json
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from stockphase import connect


def lift(c):
    z, j, h = c
    t = z[1]
    b = connect(z[-1], t)
    for i in range(235, 266):
        b[2 * (t + i)] = (b[2 * (t + i)] & 191) | (64 if j <= i < j + h else 0)
    return b


def test(c):
    t = c[0][1]
    b = lift(c)
    r = next(rows(run(b[: 2 * (t + 270)], False)))
    if r[7] >= 20 and r[9] > 95:
        a = next(rows(run(b[: 2 * (t + 472)], False)))
        if a[7]:
            hp = sum(
                max(0, int(x) - 899) for x in re.findall(r"\|342,\d+,\d+,(\d+),", a[-1])
            )
            return hp, a[16], a[7], a[12], r[3], r[4], r[9], c


if __name__ == "__main__":
    opts = [z for z in json.loads(Path(".local/stockphase").read_text()) if z[3] == 20]
    cases = list(product(opts, range(237, 250), range(1, 15)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        Counter(z[1] for z in out),
        out[:1],
        min(out, key=lambda z: abs(z[4] - 54648) + abs(z[5] - 81665), default=None),
    )
    Path(".local/stocklift").write_text(json.dumps(out))
