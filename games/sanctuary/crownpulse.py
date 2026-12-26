import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from select_run import compact

v = encode(Path("pressapproach.txt").read_text())


def pulse(c):
    start, end, offset, lead = c
    b = bytearray(v[: 2 * 14516])
    for i in range(14434, 14516):
        shoot = i >= lead and (i - lead) % 2 == 0
        x = 1 if shoot and (i - lead) % 4 == offset else 2
        b[2 * i] = x + 128 * shoot
        b[2 * i + 1] = 128 * shoot + (i == start) + 2 * (i == end)
    return bytes(b)


def test(c):
    b = pulse(c)
    r = next(rows(run(b[:-2], False)))
    if r[16] not in (221, 222) or r[7] != 21:
        return
    a = list(rows(run(b).split("@ 14480 ", 1)[1]))
    t = next(p[0] for p in a if p[16] in (221, 222))
    z = b[: 2 * t] + v[2 * 14516 :]
    ammo = next(rows(run(z[: 2 * (t + 249)], False)))[14]
    assert keyboard(z) == z
    p = next(rows(run(z, False)))
    return [-p[1], p[2], t, c, ammo, p[:19]]


if __name__ == "__main__":
    jobs = [
        c
        for c in product(
            range(14434, 14445), range(14485, 14505), [0, 2], range(14434, 14439)
        )
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("crownpulse-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        _, _, t, c, *_ = out[0]
        Path("crownpulse.txt").write_text(compact(pulse(c)[: 2 * t] + v[2 * 14516 :]))
