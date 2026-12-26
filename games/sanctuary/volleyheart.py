import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlydevil import base, offset
from volleyspare import keyboard, rows, run, spare

cases = [spare((16054, 16061, 4, 4, 128)), spare((16054, 16059, 2, 2, 128))]


def pause(q):
    b, start, n = q
    v = bytearray(cases[b])
    for i in range(16725, 16821):
        k = 2 * (i + offset)
        v[k : k + 2] = base[k : k + 2]
        if start <= i < start + n:
            v[k] &= 115
            v[k + 1] &= 127
    assert keyboard(v) == v
    return v


def test(q):
    w = pause(q)
    r = next(rows(run(w[: 2 * 16982], False)))
    if r[7] < 18 or not r[9]:
        return
    p = next(rows(run(w + bytes(80), False)))
    return [-p[1], p[2], q, r[:17], p[:17]]


if __name__ == "__main__":
    jobs = list(product(range(2), range(16725, 16780, 2), range(16, 42, 2)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("volleyheart.json").write_text(json.dumps(out) + "\n")
