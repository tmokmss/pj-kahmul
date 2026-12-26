import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownpulse import pulse, v
from keymap import keyboard
from run import rows, run
from select_run import compact


def alter(q):
    c, i, n, d = q
    z = bytearray(pulse(c))
    for k in range(i, min(i + n, 14516)):
        z[2 * k] = (z[2 * k] & 192) | d
    return bytes(z)


def test(q):
    z = alter(q)
    r = next(rows(run(z[:-2], False)))
    if r[16] not in (221, 222) or r[7] != 21:
        return
    t = next(p[0] for p in rows(run(z).split("@ 14480 ", 1)[1]) if p[16] in (221, 222))
    b = z[: 2 * t] + v[2 * 14516 :]
    assert keyboard(b) == b
    ammo = next(rows(run(b[: 2 * (t + 249)], False)))[14]
    p = next(rows(run(b, False)))
    return [-p[1], p[2], t, q, ammo, p[:19]]


if __name__ == "__main__":
    jobs = list(
        product(
            [
                (14440, 14495, 0, 14436),
                (14438, 14492, 0, 14438),
                (14440, 14493, 0, 14436),
            ],
            range(14434, 14515),
            [1, 2, 3],
            [1, 2, 4, 8],
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("crownspare-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        _, _, t, q, *_ = out[0]
        Path("crownspare.txt").write_text(compact(alter(q)[: 2 * t] + v[2 * 14516 :]))
