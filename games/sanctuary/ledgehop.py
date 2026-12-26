import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gapfallcheck import winner
from keymap import keyboard
from run import rows, run


def hop(c):
    j, n, m, k = c
    b = bytearray(winner[: 2 * j])
    for t in range(j, k + 32):
        jump = t < j + n or j + n < t < j + n + m + 1 or k <= t < k + 12
        b += keyboard(bytes([1 | 64 * jump | 128 * (t % 2), 0]))
    return b


def test(c):
    b = hop(c)
    p = next(rows(run(b, False)))
    if p[3] >= 1414 * 512 or p[7] == 0:
        return
    a = rows(run(b).split("@ 8160 ", 1)[1])
    q = next(
        (
            p
            for p in a
            if p[3] < 1414 * 512 and p[4] <= 176 * 512 and p[8] >= 35 and p[2] < 2510
        ),
        None,
    )
    if q:
        return [q[2], c, q[:15]]


if __name__ == "__main__":
    jobs = [
        c
        for c in product(
            range(8162, 8172), range(1, 6), range(3, 15), range(8179, 8192, 2)
        )
        if sum(c[:3]) + 2 < c[3]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("ledgehop-search.json").write_text(json.dumps(out) + "\n")
