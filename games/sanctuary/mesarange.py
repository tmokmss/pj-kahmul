import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from keymap import keyboard
from run import rows, run
from stairverify import winner


def shot(c):
    end, i, j = c
    b = bytearray(winner)
    for k in range(9120, 9147):
        fire = k in (i, j) or (k <= end and k % 2 == 0)
        b[2 * k] = (b[2 * k] & 127) + 128 * fire
        b[2 * k + 1] = (b[2 * k + 1] & 124) + 128 * fire + (k == i - 4)
    return bytes(b)


def test(c):
    z = shot(c)
    _, i, j = c
    states = {p[0]: p for p in rows(run(z[: 2 * 9175]).split("@ 9119 ", 1)[1])}
    r = states[9175]
    ammo = [states[k][14] for k in (i, i + 1, j, j + 1)]
    m = re.search(r"\|322,864,184,(\d+),(\d+)", r[-1])
    if not m:
        return
    a = []
    if m[2] == "2" and r[12] == 3:
        assert z == keyboard(z)
        a = next(rows(run(z, False)))[:19]
    return [int(m[1]), -int(m[2]), c, r[:15], a, ammo]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (e, i, i + g)
        for i in range(9124, 9140)
        for e in range(9120, i - 3, 2)
        for g in range(4, 8)
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        sum(bool(r[4]) for r in out),
        sum(r[5] == [28, 27, 27, 26] for r in out),
        out[:1],
    )
    Path("mesarange-search.json").write_text(json.dumps(out) + "\n")
