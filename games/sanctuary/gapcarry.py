import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from detach import off, on
from hammerreturncheck import selected
from keymap import keyboard
from run import encode, rows, run

v = selected[2]


def carry(c):
    i, j, k, m = c
    b = (
        v[: 2 * i]
        + keyboard(bytes([v[2 * i] | 32, v[2 * i + 1]]))
        + off
        + keyboard(encode("l li"))
        + on
    )
    for t in range(i + 3, 9200):
        x = 1
        if j <= t < k or t > k and t != k + m:
            x |= 64
        if t < 9141 and t % 2:
            x |= 128
        b += keyboard(bytes([x, 1 if t == 9141 else 0]))
    return b


def test(c):
    b = carry(c)
    r = next(rows(run(b, False)))
    if r[3] >= 642 * 512 or r[7] < 34:
        return
    p = next(
        (
            p
            for p in rows(run(b).split("@ 9340 ", 1)[1])
            if p[3] < 642 * 512 and p[4] < 183 * 512
        ),
        None,
    )
    if p:
        return [p[2], c, p[:15]]


if __name__ == "__main__":
    jobs = [
        c
        for c in product(
            range(9090, 9115, 2),
            range(9120, 9144, 2),
            range(9141, 9159, 2),
            [12, 16, 20],
        )
        if c[1] < c[2]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("gapcarry-search.json").write_text(json.dumps(out) + "\n")
