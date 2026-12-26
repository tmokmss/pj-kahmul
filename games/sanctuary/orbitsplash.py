import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownpulse import v
from keymap import keyboard
from run import rows, run
from select_run import compact


def splash(q):
    i, n, d = q
    z = bytearray(v)
    k = 2 * (14516 + i)
    z[k - 1] |= 1
    z[k + 1 + 2 * (n - 1)] |= 2
    z[k] = (z[k] & 64) | 128 | d
    z[k + 1] |= 128
    z[k - 2] &= 127
    z[k - 1] &= 127
    return bytes(z)


def test(q):
    z = splash(q)
    r = next(rows(run(z[: 2 * 14952], False)))
    hp = [int(x) for x in re.findall(r"\|342,\d+,\d+,(\d+)", r[-1])]
    if len(hp) != 8 or max(hp) > 904:
        return
    if r[16] not in (400, 401):
        return [99999, q, r[:19], [], hp]
    a = next(
        p for p in rows(run(z[: 2 * 14953]).split("@ 14920 ", 1)[1]) if p[16] == 400
    )
    w = z[: 2 * 15100] + z[2 * (15100 + 14953 - a[0]) :]
    assert keyboard(w) == w
    p = next(rows(run(w, False)))
    return [a[0], q, a[:19], p[:19], hp]


if __name__ == "__main__":
    jobs = list(product(range(355, 429), [1, 3, 5, 7, 9], [2, 4, 8]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] < 14953 for x in out), out[:1])
    Path("orbitsplash-search.json").write_text(json.dumps(out) + "\n")
    for i, q, _, p, _ in out:
        if p and p[1] == 91:
            z = splash(q)
            Path("orbitsplash.txt").write_text(
                compact(z[: 2 * 15100] + z[2 * (15100 + 14953 - i) :])
            )
            break
