import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from relayfall import bomb, fall, keyboard, rows, run


def jump(c):
    z, j, h, t, g = c
    w = fall((z, 4780, 4, 0))
    for i in range(4794, 4836):
        f = (64 if i < j + h and i >= j or i >= j + h + 1 else 0) | (
            128 if i in (t, t + g) else 0
        )
        w[2 * i] = 1 | f
        w[2 * i + 1] = f
    assert keyboard(w) == w
    return w


def test(c):
    r = next(rows(run(jump(c)[:9730], False)))
    return bomb(r, 672, 200), bomb(r, 864, 184), -r[14], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(
        product(
            [1, 2, 5], range(4794, 4798), range(6, 12), range(4804, 4819), [4, 6, 8]
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(r[0] for r in out), out[:3])
    Path(".local/relayjump").write_text(json.dumps(out))
