import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from relayjoin import compact, join, keyboard, rows, run, starts


def snake(c):
    i, t, off = c
    w = join((i, 2, 5000, 0))
    w[2 * 5966 + 1] &= 252
    w[2 * t + 1] |= 2
    for j in range(5966 - off, 5966):
        w[2 * j] &= 127
        w[2 * j + 1] &= 127
    assert keyboard(w) == w
    return w


def test(c):
    r = next(rows(run(snake(c), False)))
    return -r[1], r[2], r[15], c


if __name__ == "__main__":
    cases = list(product(range(len(starts)), range(5925, 5954, 2), range(0, 32, 2)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(r[0] for r in out), out[:3])
    Path(".local/relaysnake").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][1] < 6394:
        w = snake(out[0][-1])
        n = next(r[0] for r in rows(run(w)) if r[1] == 91)
        Path("relaysnake.txt").write_text(compact(w[: 2 * n]))
