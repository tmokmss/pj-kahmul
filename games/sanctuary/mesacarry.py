import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesasecond import attack, new, offset
from run import rows, run

src = attack((9095, 9096, 0, 1))


def launch(q):
    cut, swap, delay, gap = q
    v = bytearray(src[: 2 * (offset + 9109)])
    for i in range(9109, 9147 - cut):
        shot = (i < swap and i % 2) or i in (swap + delay, swap + delay + gap)
        v += bytes([65 + 128 * bool(shot), 64 + 128 * bool(shot) + (i == swap)])
    v += new[2 * 9147 :]
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    z = launch(q)
    r = next(rows(run(z[: 2 * (9177 + offset - q[0])], False)))
    if r[11:13] != [10, 3]:
        return
    a = list(rows(run(z[: 2 * (9260 + offset - q[0])]).split("@ 9140 ", 1)[1]))
    hits = [
        next((p[2] for p in a if re.search(rf"\|322,{x},\d+,\d+,2\b", p[-1])), 9999)
        for x in (864, 672)
    ]
    return [*hits, q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(4, 13), range(9109, 9125), [3, 4, 5], range(4, 8)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1], sorted(out, key=lambda r: r[1])[:1])
    Path("mesacarry-search.json").write_text(json.dumps(out) + "\n")
