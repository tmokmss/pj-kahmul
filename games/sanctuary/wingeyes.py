import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownwing import wing
from keymap import keyboard
from run import rows, run
from select_run import compact

t = 14511


def route(i):
    return wing(((14440, 14502, 0, 14436), t, i, 2, 4))


b = route(148)


def aim(z, q):
    i, n, d, h = q
    v = bytearray(z)
    for k in range(t + i, t + i + n):
        v[2 * k] = (v[2 * k] & 243) | d
        if h:
            v[2 * k] = (v[2 * k] & 127) | 128 * ((k - i - t) % 2 == 0)
            v[2 * k + 1] = (v[2 * k + 1] & 127) | (v[2 * k] & 128)
    return bytes(v)


def test(q):
    z = aim(b, q)
    r = next(rows(run(z[: 2 * (t + 437)], False)))
    hp = [int(x) for x in re.findall(r"\|342,\d+,\d+,(\d+)", r[-1])]
    if len(hp) != 8 or not r[7]:
        return
    p = next(rows(run(z, False)))[:19] if max(hp) < 900 else []
    return [sum(max(0, x - 899) for x in hp), q, hp, r[:19], p]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(363, 435), [1, 2, 3, 5, 7, 10, 14], [0, 4, 8], [0, 1])
        if aim(b, q) != b
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == 0 for x in out), out[:1])
    Path("wingeyes-search.json").write_text(json.dumps(out) + "\n")
    for _, q, _, _, p in out:
        if p and p[1] == 91:
            z = aim(b, q)
            assert keyboard(z) == z
            Path("wingeyes.txt").write_text(compact(z))
            break
