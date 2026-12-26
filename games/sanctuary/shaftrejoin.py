import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from select_run import compact
from shaftair import fall, keyboard, rows, run
from shaftcatch import base


def join(q):
    n, shot, boost, stop, advance = q
    z = (
        fall((n, shot, boost, 1))[: 2 * stop]
        + base[2 * 802 : 2 * 820]
        + base[2 * (820 + advance + stop - 802) :]
    )
    assert keyboard(z) == z
    return z


def test(q):
    z = join(q)
    p = next(rows(run(z[: 2 * (829 - q[-1])], False)))
    if p[12:14] != [2, 1] or p[4] < 490 * 512:
        return
    r = next(rows(run(z, False)))
    return [-r[1], r[2], q, p[:15], r[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(
            range(2, 5), range(793, 801), range(794, 801), range(798, 805), range(1, 5)
        )
        if max(q[1], q[2] + 1) < q[3]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("shaftrejoin-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("shaftrejoin.txt").write_text(compact(join(out[0][2])))
