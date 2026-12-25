import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from adaptive import live
from relayproof import encode, keyboard, rows, run, shoot, w
from select_run import compact


def check(c):
    prefix = shoot((*c, 1))[: 6179 * 2]
    fixed = prefix + w[6179 * 2 :]

    def choose(r, actions):
        if r[16] == 501:
            return
        return "usb" if not len(actions) % 2 else "u"

    keys, r = live(compact(prefix), choose, 140)
    assert r[16] == 501
    new = encode(keys) + w[6179 * 2 :]
    assert keyboard(new) == new
    if c == (6072, 4, 6129):
        assert new == w
    result = [next(rows(run(keys + bytes(300), False)))[:8] for keys in (fixed, new)]
    return c, r[0], *result


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        out = list(
            pool.map(check, product(range(6070, 6075), range(2, 7), range(6127, 6132)))
        )
    for i in (2, 3):
        print(
            Counter(r[i][1] for r in out),
            Counter(r[i][2] for r in out if r[i][1] == 91),
        )
    Path("relaylive.json").write_text(json.dumps(out) + "\n")
