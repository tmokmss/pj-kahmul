import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlydevil import change, keyboard, offset, rows, run

v = change((16897, 0))


def shot(q):
    i, d = q
    w = bytearray(v)
    k = 2 * (i + offset)
    w[k] = (w[k] & 115) | d
    w[k + 1] = (w[k + 1] & 127) | (d & 128)
    return bytes(w)


def test(q):
    w = shot(q)
    r = next(rows(run(w[: 2 * (17070 + offset)], False)))
    if r[16] < 400 or not r[7]:
        return
    e = next(rows(run(w, False)))
    return [-e[1], -e[2], q, r[:19], e[:17]]


if __name__ == "__main__":
    assert keyboard(v) == v
    jobs = [q for q in product(range(16901, 17058), [0, 128, 132, 136]) if shot(q) != v]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("curlyeye.json").write_text(json.dumps(out) + "\n")
