import json
import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from snakesupply import base


def relay(c):
    b, g, t = c
    w = bytearray(base)
    for i in range(b - 5, 4806):
        w[2 * i] &= 127
        w[2 * i + 1] &= 124
        if i in (b, b + g, t):
            w[2 * i] |= 128
            w[2 * i + 1] |= 128
    w[2 * (b - 5) + 1] |= 1
    assert keyboard(w) == w
    return w


def bomb(r, x, y):
    m = re.search(rf"\|322,{x},{y},(\d+),(\d+)", r[-1])
    return int(m[1]) if m else 1000


def test(c):
    w = relay(c)
    r = next(rows(run(w[:9606], False)))
    if r[12] != 3 or bomb(r, 864, 184) > 968:
        return
    q = next(rows(run(w[:9732], False)))
    return bomb(q, 672, 200), -q[14], q[7], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = [
        (b, g, t)
        for b, g, t in product(range(4740, 4775), range(4, 19), range(4796, 4802))
        if b + g <= 4781
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:3])
    Path(".local/relayxp").write_text(json.dumps(out))
