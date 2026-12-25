import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastproof import new
from run import rows, run
from select_run import compact


def wall(c):
    t, h, j, d = c
    v = bytearray(new[: 2 * (6034 - d)])
    for i in range(5943, 6024):
        v[2 * i] = (v[2 * i] & ~64) + 64 * (
            t <= i < t + h or j <= i < j + 2 or j + 3 <= i < j + 53
        )
    return v + new[12068:] + bytes(120)


def test(c):
    v = wall(c)
    a = next(rows(run(v[: 2 * (6039 - c[3])], False)))
    if a[16] != 101:
        return
    e = next(rows(run(v, False)))
    return -e[1], e[2], a[3:7], c


if __name__ == "__main__":
    cases = list(
        product(range(5943, 5953), range(1, 7), range(5957, 5971), range(1, 9))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(r[0] == -91 for r in out), out[:3])
    Path(".local/blastwall").write_text(json.dumps(out))
    if out and out[0][0] == -91 and out[0][1] < 6409:
        v = wall(out[0][-1])
        n = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("blastwall.txt").write_text(compact(v[: 2 * n]))
