import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from volleyhall import fast, keyboard, rows, run


def ninth(q):
    start, back, n = q
    w = bytearray(fast)
    for i in [14359, 15938]:
        w[2 * i] &= 127
        w[2 * i + 1] &= 127
    w[2 * 17753 + 1] &= 254
    w[2 * start + 1] |= 1
    w[2 * 17845 + 1] &= 253
    w[2 * (17770 + 3 * back) + 1] |= 2
    for i in range(17758 - n, 17758, 2):
        w[2 * i] |= 128
        w[2 * i + 1] |= 128
    assert keyboard(w) == w
    return bytes(w) + bytes(80)


def test(q):
    w = ninth(q)
    r = next(rows(run(w, False)))
    return [-r[1], r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = list(product(range(17738, 17761), range(23, 33), range(6)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(r[0] == -91 for r in out), out[:1])
    Path("volleynine.json").write_text(json.dumps(out) + "\n")
