import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from relayxp import base, bomb, keyboard, relay, rows, run


def fall(c):
    z, t, k, d = c
    w = bytearray(base) if z == 0 else relay((4768, 6 + z, 4801))
    for i in range(4779, 4795):
        w[2 * i] &= 127
        w[2 * i + 1] &= 127
        if i == t or i == t + d:
            w[2 * i] |= 128 + k
            w[2 * i + 1] |= 128
    assert keyboard(w) == w
    return w


def test(c):
    r = next(rows(run(fall(c)[:9590], False)))
    return -r[12], -r[13], bomb(r, 864, 184), r[14], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(
        product([0, 1, 2, 3, 4, 5, 6], range(4780, 4794), [0, 4, 8], [0, 2, 3, 4, 5])
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter((r[0], r[1]) for r in out), out[:3])
    Path(".local/relayfall").write_text(json.dumps(out))
