import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from ledge import encode, keyboard, rows, run, v


def aim(c):
    h, u, x, y, f = c
    b = v[: 2 * 3319] + encode(f"ljo47 l ljsob{h} lsb ujo{u} l ljo{x} l ujo{y} lq")
    k = len(b) // 2
    b += encode("ljo85")
    for i in [k + f, k + f + 4]:
        b[2 * i] |= 128
        b[2 * i + 1] |= 128
    b[2 * (k + f + 5) + 1] |= 1
    assert keyboard(b) == b
    return b


def test(c):
    b = aim(c)
    p = next(rows(run(b[: 2 * 3481], False)))
    if not any(
        s.startswith("322,1648,") and s.strip().endswith(",2") for s in p[-1].split("|")
    ):
        return
    a = list(rows(run(b[: 2 * 3500])))
    t = next(
        p[0]
        for p in a[3410:]
        if any(
            s.startswith("322,1648,") and s.strip().endswith(",2")
            for s in p[-1].split("|")
        )
    )
    land = next((r for r in a[3420:] if r[10] & 8), None)
    return t, land[:10] if land else [], c


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = [
        c
        for c in product(
            range(19, 27), range(7, 15), range(4, 18, 2), range(3, 10), range(3)
        )
        if 14 <= sum(c[1:4:2]) <= 19
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(bool(x[1]) for x in out), out[:2])
    Path(".local/ledgeaim").write_text(json.dumps(out))
