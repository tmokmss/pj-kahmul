import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from bypassproof import b
from run import rows, run


def change(c):
    t, k, d, p = c
    v = bytearray(b)
    v[2 * 9585 + 1] = 0
    v[2 * t + 1] = 2
    for i in range(9578, 9607):
        v[2 * i] = (1 if (i - d) % 4 == 0 else 2) + 128 * (
            (i - p) % 2 == 0 and not (k <= i < k + 2)
        )
    return v


def test(c):
    v = change(c)
    r = next(rows(run(v[:19216] + bytes([0, 1]), False)))
    if r[16] == 222 and r[14] >= 12:
        return -r[14], r[15], c


if __name__ == "__main__":
    cases = list(product(range(9577, 9589), range(9578, 9591, 2), range(4), range(2)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(x[0] for x in out), out[:3])
    Path(".local/phaseammo").write_text(json.dumps(out))
