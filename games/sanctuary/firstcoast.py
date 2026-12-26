import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from detach import encode, keyboard, off, on, rows, run

base = encode(Path("centerxp.txt").read_text())


def flight(c):
    j, t, h, l, coast = c
    b = bytearray(base[: 2 * 7208])
    for i in range(7208, t):
        b += keyboard(
            bytes([1 | (192 if j <= i < t - 1 else 128 if i == t - 1 else 0), 0])
        )
    b += keyboard(
        encode(f"uj{h - l} luj{l}" if 0 < l < h else f"luj{h}" if l else f"uj{h}")
    )
    b[-1] |= 2
    b += keyboard(encode("ls lj3 ljs ljp"))
    if coast:
        b += (
            keyboard(encode("lj") * (coast - 1) + encode("lji"))
            + off
            + keyboard(encode("l li"))
            + on
        )
    return b


def test(c):
    b = flight(c)
    a = list(rows(run(b + encode("l65" if c[-1] else "ljo65")).split("@ 7205 ", 1)[1]))
    hit = next((r for r in a if re.search(r"\|322,1648,56,\d+,2\b", r[-1])), None)
    if not hit:
        return
    land = next(
        (r for r in a if r[3] < 1888 * 512 and r[4] == 80 * 512 and r[10] & 8), None
    )
    return [hit[2], land[2] if land else 9999, c, land[:15] if land else a[-1][:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (j, t, h, l, 46 - h - 3 - d if d >= 0 else 0)
        for j, t, h, d in product(
            range(7209, 7213), range(7229, 7239), range(15, 21), [-1, 0, 5, 10]
        )
        for l in [h, h - 6]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    ok = [r for r in out if r[1] < 9999]
    print(len(jobs), len(out), len(ok), out[:1], ok[:1])
    Path("firstcoast-search.json").write_text(json.dumps(out) + "\n")
