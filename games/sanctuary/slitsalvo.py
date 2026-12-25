import os
import re
from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from select_run import compact
from slitchest import chest


def salvo(c):
    z, t, w, p, d = c
    b = bytearray(chest(z))
    end = 1944 + z[0]
    for i in range(5420, end):
        b[2 * i + 1] = 2 if i == end - w else 0
        b[2 * i] = (b[2 * i] & 127) | (
            128 if i == end - t or (i >= end - w + p and (end - i) % d == 0) else 0
        )
    return b


def test(c):
    b = salvo(c)
    r = next(rows(run(b[: 2 * (c[0][0] + 2310)], False)))
    m = re.search(r"\|322,336,184,(\d+),(\d+)", r[-1])
    if m and m[2] == "2":
        e = next(rows(run(b, False)))
        return -e[1], e[2], r[2], e[3] // 512, c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    opts = literal_eval(Path(".local/slitjump").read_text())
    zs = list({z[0]: z for z in reversed(opts) if z[0] < 3570}.values())[::-1]
    cases = list(product(zs, range(29, 40), [27, 28, 29], range(1, 5), [2, 4]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:1])
    Path(".local/slitsalvo").write_text(repr(out))
    if out:
        b = salvo(out[0][-1])
        end = next((r[0] for r in rows(run(b)) if r[1] == 91), out[0][-1][0][0] + 2310)
        Path("slitsalvo.txt").write_text(compact(b[: 2 * end]))
