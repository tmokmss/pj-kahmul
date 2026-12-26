import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesahoverguard import guard, rows, run
from mesahurteye import base
from select_run import compact

src = guard((40, 11680, 10, 0))


def exit_keys(q):
    start, stop, left, down = q
    v = bytearray(src[: 2 * down])
    for i in range(11674, down):
        v[2 * i] = (v[2 * i] & 252) | (2 if start <= i < stop else int(i >= left))
    return bytes(v) + src[2 * 11761 : 2 * 11841]


def test(q):
    v = exit_keys(q)
    r = next(rows(run(v, False)))
    if r[1] != 85 or r[7] < 22 or r[2] > 3579:
        return
    return [r[2], q, r[:15]]


def finish(q):
    v = exit_keys(q)
    i = next(r[0] for r in rows(run(v)) if r[1] == 85)
    w = v[: 2 * i] + base[2 * 11786 :]
    assert keyboard(w) == w
    return w


if __name__ == "__main__":
    jobs = list(
        product(
            range(11677, 11682),
            range(11717, 11724),
            range(11731, 11738),
            range(11756, 11763),
        )
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1], flush=True)
    Path("mesahoverexit.json").write_text(json.dumps(out) + "\n")
    for tick, q, _ in out:
        w = finish(q)
        a = list(rows(run(w)))
        if a[-1][1] == 91:
            print(tick, q, a[-1][:17])
            Path("mesahoverfinish.txt").write_text(compact(w[: 2 * a[-1][0]]))
            break
