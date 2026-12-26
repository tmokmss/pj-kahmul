import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from ridgeverify import winner
from run import encode, rows, run
from select_run import compact


def fall(q):
    start, end, turn, length = q
    return (
        winner[: 2 * start]
        + keyboard(encode(f"dj ldj{end - start - 1} l{turn - end} lj{length}"))
        + winner[504:]
    )


def test(q):
    z = fall(q)
    cut = len(winner) // 2 - len(z) // 2
    r = next(rows(run(z[: 2 * (407 - cut)], False)))
    if r[7] == 50 and r[4] >= 174879 and r[3] >= 34304:
        result = next(rows(run(z, False)))
        return [-result[1], result[2], q, r[:15], result[:15]]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(216, 224), range(228, 248), range(237, 251), range(1, 6))
        if q[1] < q[2] and q[2] + q[3] < 252
    ]
    with ThreadPoolExecutor(2) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("ridgedrop-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 5877:
        Path("ridgedrop.txt").write_text(compact(fall(out[0][2])))
