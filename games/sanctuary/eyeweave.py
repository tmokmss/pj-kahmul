import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from eyelinger import change, winner
from keymap import keyboard
from run import encode, rows, run
from select_run import compact

variants = [winner, change((14488, 12, 1, 8))]


def weave(q):
    index, start, width, period, count = q
    src = variants[index]
    z = bytearray(src + encode(".16"))
    offset = 15578 + (len(src) - len(winner)) // 2
    for n in range(count):
        t = start + period * n
        if t + width >= 28:
            break
        z[2 * (offset + 3 * t) + 1] |= 2
        z[2 * (offset + 3 * (t + width)) + 1] |= 1
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    r = next(rows(run(weave(q), False)))
    return [-r[1], r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = sorted(
        {
            (v, t, w, p, c)
            for v, t, w, p, c in product(
                [0, 1], range(1, 27), [1, 2, 3], [4, 8], [1, 2, 7]
            )
            if t + w < 28 and (c != 1 or p == 4) and (c == 1 or t + w + p < 28)
        }
    )
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(x[0] == -91 for x in out), out[:1])
    Path("eyeweave-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91 and out[0][1] < 5872:
        z = weave(out[0][2])
        a = list(rows(run(z)))
        stop = next(t[0] for t in a if t[1] == 91)
        Path("eyeweave.txt").write_text(compact(z[: 2 * stop]))
