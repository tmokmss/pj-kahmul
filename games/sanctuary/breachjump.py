import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run

base = encode(Path("salvosave.txt").read_text())


def jump(q):
    n, release, boost, first, gap = q
    v = bytearray(base)
    for i in range(9393, 9434):
        x = (
            1
            + 64 * (i < release or i >= boost)
            + 128 * (i in (9402, 9404, 9406, 9408, 9410, first, first + gap))
        )
        v[2 * i : 2 * i + 2] = bytes((x, (x & 192) + 2 * (i == 9401) + (i == 9411)))
    del v[2 * (9393 - n) : 2 * 9393]
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = jump(q)
    r = next(rows(run(v[: 2 * 9463], False)))
    if not re.search(r"\|322,672,200,\d+,2\b", r[-1]):
        return
    a = list(rows(run(v[: 2 * 9464]).split("@ 9432 ", 1)[1]))
    p = next(r for r in a if re.search(r"\|322,672,200,\d+,2\b", r[-1]))
    return [p[2], q, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert jump((0, 9402, 9407, 9414, 4)) == base
    jobs = list(
        product(
            range(1, 6), range(9400, 9406), range(9406, 9410), range(9412, 9418), [4, 5]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("breachjump.json").write_text(json.dumps(out) + "\n")
