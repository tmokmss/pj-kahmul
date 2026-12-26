import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from pulseverify import winner
from run import encode, rows, run


def fly(q):
    jump, hold, boost, drop = q
    z = bytearray(winner[: 2 * 7730])
    for i in range(7730, boost):
        x = 1 + 64 * (jump <= i < jump + hold) + 128 * (i % 2 == 0)
        z += bytes((x, x & 192))
    z += winner[2 * 7744 : 2 * 7964] + encode("l") * (drop - 7964) + encode("djo d30")
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = fly(q)
    a = rows(run(z).split("@ 7960 ", 1)[1])
    r = next((r for r in a if r[10] & 8 and r[4] > 140 * 512), None)
    if r and 1565 * 512 < r[3] < 1604 * 512:
        return [r[2], q, r[:15]]


if __name__ == "__main__":
    assert fly((7735, 8, 7744, 7985))[:15972] == winner[:15972]
    jobs = [
        q
        for q in product(
            range(7731, 7743), range(1, 14), range(7742, 7746), range(7981, 7991)
        )
        if q[0] + q[1] < q[2]
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("archlaunch-search.json").write_text(json.dumps(out) + "\n")
