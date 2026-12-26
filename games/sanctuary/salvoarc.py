import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from flarecheck import keys
from keymap import keyboard
from run import encode, rows, run

base = keys[-1]


def arc(q):
    lift, turn, first, gap = q
    z = bytearray(base[: 2 * 7420])
    for i in range(7420, 7454):
        fire = i in (first, first + gap)
        x = (
            1
            + 64 * (i not in (lift - 1, turn))
            + 4 * (lift <= i < turn and not fire)
            + 128 * (i < lift or fire)
        )
        z += bytes((x, (x & 192) + 2 * (i == first - 1) + (i == first + gap + 1)))
        if i == first and gap == 1:
            z[-2] |= 32
            z[-1] |= 16
            z += encode(". e")
    z += base[2 * 7454 :]
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    v = arc(q)
    m = len(v) - len(base)
    a = list(rows(run(v[: 15414 + m]).split("@ 7680 ", 1)[1]))
    p = next((r for r in a if re.search(r"\|322,1648,56,\d+,2\b", r[-1])), None)
    if p:
        return [p[2], q, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert arc((7425, 7442, 7442, 4)) == base
    jobs = list(
        product(range(7422, 7429), range(7439, 7446), range(7438, 7445), range(1, 6))
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("salvoarc.json").write_text(json.dumps(out) + "\n")
