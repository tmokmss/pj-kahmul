import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gapcarry import v
from gapjump import jump
from keymap import keyboard
from run import encode, rows, run
from select_run import compact

starts = [jump(r[2]) for r in json.loads(Path("gapjump-search.json").read_text())]


def fall(c):
    k, l, r, t, n = c
    b = bytearray(starts[k])
    d = (len(b) - len(v)) // 2
    for i in range(9996, 10035):
        j = 2 * (i + d)
        b[j] = b[j] & 252 | (2 if l <= i < r else 1)
        if i < 10002:
            b[j] &= 127
            b[j + 1] &= 127
    for i in range(10100, 10125):
        j = 2 * (i + d)
        for h in [j, j + 1]:
            b[h] = b[h] & 191 | (64 if t <= i < t + n else 0)
    return b


def test(c):
    b = fall(c)
    d = (len(b) - len(v)) // 2
    p = next(rows(run(b[: 2 * (10222 + d)], False)))
    if p[7] != 34 or p[16] != 101:
        return
    r = next(rows(run(b, False)))
    return [-r[1], r[2], c, p[:19], r[:15]]


if __name__ == "__main__":
    assert fall((0, 10004, 10022, 10111, 7)) == encode(Path("gapfall.txt").read_text())
    jobs = list(
        product(
            [0],
            range(10000, 10010),
            range(10018, 10030),
            range(10109, 10114),
            [5, 6, 7, 8],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("gapfall-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        b = fall(out[0][2])
        assert keyboard(b) == b
        assert encode(compact(b)) == b
