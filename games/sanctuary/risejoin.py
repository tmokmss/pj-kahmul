import json
import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from risegate import base
from risejump import jump
from run import rows, run


def join(c):
    z, f, w, p = c
    t = z[0] + 1944
    b = jump(z[-1])[: 2 * t] + base[11020:]
    for i in range(5460, t):
        b[2 * i + 1] = 2 if i == t - w else 0
        b[2 * i] = (b[2 * i] & 127) | (
            128 if i == t - f or i > t - w and i % 4 == p else 0
        )
    return b


def check(c):
    b = join(c)
    r = next(rows(run(b[: 2 * (3593 + 2269)], False)))
    hp = re.findall(r"\|322,3\d\d,184,(\d+),(\d+)", r[-1])
    if len(hp) == 2 and hp[-1][0] != "1000":
        e = next(rows(run(b, False)))
        return -e[1], e[2], int(hp[-1][0]), int(hp[-1][1]), r[2], e[3] // 512, c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    opts = json.loads(Path(".local/risejump").read_text())
    zs = list({(z[0], z[-1][0]): z for z in opts}.values())
    cases = list(product(zs, range(26, 44), [19, 22, 25], range(4)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(check, cases)))
    print(
        len(cases),
        len(out),
        Counter((z[0], z[3]) for z in out),
        out[:1],
        min(out, key=lambda z: z[2], default=None),
    )
    Path(".local/risejoin").write_text(json.dumps(out))
