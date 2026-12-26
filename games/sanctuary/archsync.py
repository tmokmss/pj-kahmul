import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archfire import fire, winner
from keymap import keyboard
from run import rows, run
from select_run import compact

src = fire(json.loads(Path("archfire-search.json").read_text())[0][1])


def sync(q):
    rise, turn, jump, hold = q
    z = bytearray(src[: 2 * 8220] + src[2 * 8221 :])
    for i in range(8055, 8075):
        for m in (0, 1):
            z[2 * i + m] = (z[2 * i + m] & 191) | 64 * (i >= rise and i != rise + 2)
    for i in range(8119, 8139):
        z[2 * i] = (z[2 * i] & 192) | (2 if i < turn else 9)
    for i in range(8230, 8268):
        for m in (0, 1):
            z[2 * i + m] = (z[2 * i + m] & 191) | 64 * (i >= jump and i != jump + hold)
    z[2 * 8279 :] = winner[2 * 8281 :]
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = sync(q)
    r = next(rows(run(z[: 2 * 8281], False)))
    if r[7] != 1 or r[9] != 128 or r[3] != 817456 or abs(r[4] - 105472) > 1024:
        return
    a = next(rows(run(z, False)))
    return [-a[1], a[2], q, r[:16], a[:17]]


if __name__ == "__main__":
    jobs = list(
        product(range(8060, 8068), range(8124, 8134), range(8241, 8255, 2), [5, 6, 7])
    )
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("archsync-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("archsync.txt").write_text(compact(sync(out[0][2])))
