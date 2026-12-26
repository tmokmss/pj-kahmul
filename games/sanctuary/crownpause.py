import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownside import keyboard, rows, run, turn
from select_run import compact

v = turn((13828, 13830, 13852))
src = v[: 2 * 13940] + v[2 * 13941 :]


def omit(q):
    start, n = q
    z = bytearray(src)
    for i in range(start, start + n):
        z[2 * i] &= 127
        z[2 * i + 1] &= 127
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    e = next(rows(run(omit(q), False)))
    return [-e[1], e[2], q, e[:17]]


if __name__ == "__main__":
    jobs = sorted(
        {
            (i, n)
            for i, n in product(range(13895, 14295), [1, 8, 24, 48, 80])
            if i + n < 14300 and src[2 * i] & 128
        }
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(r[0] == -91 for r in out), out[:1])
    Path("crownpause-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("crownpause.txt").write_text(compact(omit(out[0][2])))
