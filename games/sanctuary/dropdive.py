import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from dropverify import best
from keymap import keyboard
from run import rows, run
from select_run import compact


def dive(q):
    stop, left, down, boost = q
    z = bytearray(best)
    for i in range(11082, 11129):
        direction = 2 if i < stop else int(i >= left)
        j = 0
        if i == down:
            direction = 8
            j = 64
        if i == boost:
            j = 64
        z[i * 2] = (z[i * 2] & 128) | direction | j
        z[i * 2 + 1] = (z[i * 2 + 1] & 191) | j
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = dive(q)
    r = next(rows(run(z[:22258], False)))
    if not r[7] or not r[-1].startswith(("Running(110", "WaitFade(110")):
        return
    v = z[: 2 * (11129 + r[2] - 3627)] + best[22258:]
    end = next(rows(run(v, False)))
    return [-end[1], end[2], q, r[:15], end[:15]]


if __name__ == "__main__":
    assert dive((11085, 11100, 0, 0)) == best
    jobs = [
        (s, l, d, b)
        for s, l, d in product(
            range(11083, 11088), range(11095, 11104), range(11113, 11127)
        )
        for b in [0, *range(max(11121, d + 2), 11129)]
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("dropdive-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 5865:
        _, _, q, r, _ = out[0]
        Path("dropdive.txt").write_text(
            compact(dive(q)[: 2 * (11129 + r[2] - 3627)] + best[22258:])
        )
