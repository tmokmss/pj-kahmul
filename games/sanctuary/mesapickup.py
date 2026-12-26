import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesarelease import offset, release
from run import rows, run


def omit(q):
    end, swap, k = q
    z = bytearray(release((swap, 4, end)))
    i = 2 * (k + offset)
    z[i] &= 127
    z[i + 1] &= 127
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = omit(q)
    r = next(rows(run(z[: 2 * (9170 + offset)], False)))
    if r[11:13] != [10, 3] or r[7] < 47:
        return
    a = list(rows(run(z[: 2 * (9260 + offset)]).split("@ 9140 ", 1)[1]))
    hits = [
        next((p[2] for p in a if re.search(rf"\|322,{x},\d+,\d+,2\b", p[-1])), 9999)
        for x in (864, 672)
    ]
    return [*hits, q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(range(9135, 9143), range(9115, 9122), range(9076, 9121))
        if release((q[1], 4, q[0]))[2 * (q[2] + offset)] & 128 and q[2] < q[1]
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1], sorted(out, key=lambda r: r[1])[:1])
    Path("mesapickup-search.json").write_text(json.dumps(out) + "\n")
