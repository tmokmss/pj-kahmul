import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from shaftrejoincheck import encode, fast, keyboard, rows, run


def launch(q):
    lift, turn, first = q
    z = bytearray(fast[: 2 * 7185] + keyboard(encode("lji . e")))
    for i in range(7186, 7236):
        x = (
            1
            + 64 * (i not in (lift - 1, turn))
            + 4 * (lift <= i < turn and i not in (first, first + 4))
            + 128 * (i < lift or i in (first, first + 4))
        )
        z += bytes([x, (x & 192) + 2 * (i == first - 1) + (i == first + 5)])
    z += fast[2 * 7236 :]
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    v = launch(q)
    a = list(rows(run(v[:15020]).split("@ 7460 ", 1)[1]))
    hit = next((r for r in a if re.search(r"\|322,1648,56,\d+,2\b", r[-1])), None)
    if hit:
        return [hit[2], q, hit[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(range(7194, 7213), range(7215, 7229), range(7215, 7228))
        if abs(q[1] - q[2]) <= 4
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("ridgefirst-search.json").write_text(json.dumps(out) + "\n")
