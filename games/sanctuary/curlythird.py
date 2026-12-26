import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlyspawn import edit, keyboard, offset, rows, run

healed = edit((16749, 30, 0))


def aim(q):
    i, n, d = q
    w = bytearray(healed)
    for j in range(i, i + n):
        k = 2 * (j + offset)
        w[k] = (w[k] & 115) | d
        w[k + 1] = (w[k + 1] & 127) | (d & 128)
    return bytes(w)


def test(q):
    w = aim(q)
    r = next(rows(run(w[: 2 * (17065 + offset)], False)))
    if r[16] < 400 or not r[7]:
        return
    e = next(rows(run(w, False)))
    return [-e[1], r[17], q, r[:19], e[:17]]


if __name__ == "__main__":
    jobs = {}
    for q in product(range(17013, 17058), [1, 2, 3, 4, 6, 8], [0, 128, 132, 136]):
        w = aim(q)
        assert keyboard(w) == w
        if w != healed:
            jobs[w[2 * (17013 + offset) : 2 * (17066 + offset)]] = q
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs.values())))
    print(len(jobs), len(out), out[:1])
    Path("curlythird.json").write_text(json.dumps(out) + "\n")
