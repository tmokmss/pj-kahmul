import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownalignseed import best
from keymap import keyboard
from mesahurtshot import shot
from run import rows, run


def rush(q):
    i, n = q
    v = shot((8186, 128))[: 2 * i] + best[2 * 9393 : 2 * 9607] + best[2 * (9607 + n) :]
    assert keyboard(v) == v
    return v


def test(q):
    v = rush(q)
    a = list(rows(run(v).split("@ 9580 ", 1)[1]))
    p = next((r for r in a if re.search(r"\|322,672,200,\d+,2\b", r[-1])), None)
    if not p:
        return
    b = next((r for r in a if r[3] <= 640 * 512 and r[1] == 82 and r[7]), None)
    if b:
        return [b[2], -b[7], q, p[2], b[:15], a[-1][:17]]


if __name__ == "__main__":
    jobs = list(product(range(9602, 9605), range(-10, 13)))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1], sorted(out, key=lambda t: t[1])[:1])
    Path("mesahurtrush.json").write_text(json.dumps(out) + "\n")
