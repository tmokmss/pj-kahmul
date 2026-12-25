import json
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from select_run import compact
from stocklift import lift


def aim(c):
    z, t, h, p = c
    b = lift(z)
    for i in range(t, t + h):
        j = i + z[0][1]
        b[2 * j] = (b[2 * j] & 67) | 4 | (128 if i % 2 == p else 0)
    return b


def test(c):
    b = aim(c)
    t = c[0][0][1]
    r = next(rows(run(b[: 2 * (t + 472)], False)))
    hp = sum(max(0, int(i) - 899) for i in re.findall(r"\|342,\d+,\d+,(\d+),", r[-1]))
    if hp <= 1 and r[7]:
        a = next(rows(run(b, False)))
        return -a[1], hp, a[2], r[16], a[15], c


if __name__ == "__main__":
    opts = json.loads(Path(".local/stocklift").read_text())
    cases = list(
        product(
            [opts[0][-1], opts[1][-1]],
            range(343, 379),
            [2, 3, 4, 6, 9, 13, 17],
            range(2),
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter((z[0], z[1], z[3]) for z in out), out[:1])
    Path(".local/stockaim").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        b = aim(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("stockaim.txt").write_text(compact(b[: 2 * t]))
