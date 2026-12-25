import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from bypassproof import b
from run import rows, run


def lead(c):
    s, n, d, j = c
    v = bytearray(b)
    for i in range(9523, 9607):
        v[2 * i + 1] = int(i == s) + 2 * int(i == s + n)
        if i >= s:
            v[2 * i] = (1 if (i - s - d) % 4 == 0 else 2) + 128 * (
                (i - s) % 2 == 0 and i != s + j
            )
    return v


def test(c):
    v = lead(c)
    r = next(rows(run(v[:19216] + bytes([0, 1]), False)))
    if r[16] == 222 and r[14] >= 11:
        a = list(rows(run(v[:19224])))
        t = next(r[0] for r in a[9520:] if r[16] == 222)
        return t, -r[14], a[-1][15], c


if __name__ == "__main__":
    cases = list(
        product(range(9523, 9532), range(48, 58), range(4), [48, 50, 52, 54, 56, 80])
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(x[:2] for x in out), out[:2])
    Path(".local/phaselead").write_text(json.dumps(out))
