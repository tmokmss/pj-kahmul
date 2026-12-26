import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import rows, run
from select_run import compact
from wingeyes import b, t


def lift(q, source, origin):
    s, e, j, f = q
    z = bytearray(source)
    for i in range(400, 416):
        k = 2 * (i + origin)
        x = (z[k] & 191) | 64 * (i < j or s <= i < e)
        if s <= i < e:
            x = (x & 252) | 4 if i < f else (x & 243)
        z[k] = x
        z[k + 1] = (z[k + 1] & 191) | (x & 64)
    return bytes(z)


def test(q):
    z = lift(q, b, t)
    r = next(rows(run(z[: 2 * (t + 437)], False)))
    hp = [int(x) for x in re.findall(r"\|342,\d+,\d+,(\d+)", r[-1])]
    if len(hp) != 8 or not r[7]:
        return
    p = next(rows(run(z, False)))[:19] if max(hp) < 900 else []
    return [sum(max(0, x - 899) for x in hp), q, hp, r[:19], p]


if __name__ == "__main__":
    jobs = [
        (s, e, j, f)
        for s, e, j in product(range(403, 413), range(406, 416), range(401, 408))
        if j < s < e
        for f in range(s + 1, e + 1)
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == 0 for x in out), out[:1])
    Path("winglift-search.json").write_text(json.dumps(out) + "\n")
    for _, q, _, _, p in out:
        if p and p[1] == 91:
            z = lift(q, b, t)
            assert keyboard(z) == z
            Path("winglift.txt").write_text(compact(z))
            break
