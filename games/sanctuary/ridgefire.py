import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run

base = encode(Path("butelink.txt").read_text())


def change(q):
    jump, lift, turn, first, gap = q
    z = bytearray(base)
    for k in range(7196, 7247):
        x = (
            1
            + 64 * (k not in (jump - 1, lift - 1, turn))
            + 4 * (lift <= k < turn and k not in (first, first + gap))
            + 128 * (jump <= k < lift or k in (first, first + gap))
        )
        z[2 * k : 2 * k + 2] = bytes(
            (x, (x & 192) + 2 * (k == first - 1) + (k == first + gap + 1))
        )
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = change(q)
    a = rows(run(z[:15020]).split("@ 7470 ", 1)[1])
    for r in a:
        if re.search(r"\|322,1648,56,\d+,2\b", r[-1]):
            return [r[2], q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert change((7199, 7220, 7237, 7237, 4)) == base
    jobs = [
        q
        for q in product(
            range(7198, 7201),
            range(7210, 7223),
            range(7230, 7239),
            range(7230, 7239),
            [4],
        )
        if 12 <= q[2] - q[1] <= 21 and abs(q[2] - q[3]) <= 3
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("ridgefire-search.json").write_text(json.dumps(out) + "\n")
