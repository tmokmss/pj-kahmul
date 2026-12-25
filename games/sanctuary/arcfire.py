import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run

w = bytearray(encode(Path("relaypress.txt").read_text()))


def fire(c):
    release, up, first, second = c
    v = w.copy()
    for i in range(5200, 5248):
        m = 1
        if i != release:
            m |= 64
        if release < i <= release + up:
            m = 68
        if i in (first, second) or (i >= second + 4 and (i - second) % 4 == 0):
            m |= 128
        v[2 * i] = m
        v[2 * i + 1] = (m & 192) | (2 if i == second + 1 else 0)
    assert keyboard(v) == v
    return v


def measure(v, c):
    p = next(rows(run(v[:10600], False)))
    if "901" not in p[-1].split("|")[0]:
        return
    bombs = {
        int(s.split(",")[1]): int(s.split(",")[3])
        for s in p[-1].split("|")
        if s.startswith("322,")
    }
    return bombs[336], bombs[368], p[2], p[3], p[4], c


def check(c):
    return measure(fire(c), c)


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = [
        c
        for c in product(
            range(5207, 5225, 2), range(6), range(5202, 5217, 3), range(5217, 5234, 2)
        )
        if c[3] > c[2] + 2
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(check, cases)))
    print(
        len(cases),
        len(out),
        sum(r[0] < 1000 for r in out),
        sum(r[1] <= 968 for r in out),
        out[:4],
    )
    Path(".local/arcfire").write_text(json.dumps(out))
