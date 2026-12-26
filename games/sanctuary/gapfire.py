import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gapcarry import carry
from keymap import keyboard
from run import encode, rows, run

cases = json.loads(Path("gapcarry-search.json").read_text())


def fire(c):
    idx, d, f, g, h = c
    _, (i, j, k, _), p = cases[idx]
    b = bytearray(carry((i, j, k + d, 100)) + keyboard(encode("lj50")))
    t = p[0] + f
    for u in [t, t + g, t + g + h, *range(t + g + h + 2, 9466, 2)]:
        b[2 * u] |= 128
        b[2 * u + 1] |= 128
    b[2 * (t + g + h + 1) + 1] |= 2
    return b


def test(c):
    b = fire(c)
    p = next(rows(run(b[: 2 * 9446], False)))
    h = [
        int(s.split(",")[3])
        for s in p[-1].split("|")
        if s.startswith(("322,368,", "322,336,"))
    ]
    if len(h) == 2:
        return [max(h), sum(h), c, h, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(
            [0], range(1, 12), range(0, 20, 2), [4, 6, 10, 14, 18, 22], [4, 6, 8, 10]
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] <= 968 for r in out), out[:2])
    Path("gapfire-search.json").write_text(json.dumps(out) + "\n")
