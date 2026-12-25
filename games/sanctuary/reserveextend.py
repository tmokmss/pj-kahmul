import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from reservelast import normal
from run import rows, run


def extend(c):
    delay, off, width = c
    b = bytearray(normal)
    b[19611] = 0
    b[2 * (9805 + delay) + 1] = 2
    for i in range(9805 + off, 9805 + off + width):
        b[2 * i] &= 127
    return b


def test(c):
    b = extend(c)
    r = next(rows(run(b[:19694], False)))
    if r[16] == 222:
        a = next(rows(run(b[:19694] + bytes([0, 1]), False)))
        t = next(
            i
            for i in range(9826, 9848)
            if next(rows(run(b[: 2 * i], False)))[16] == 222
        )
        e = next(rows(run(b[: 2 * t] + b[19694:], False)))
        return -e[1], t, -a[14], r[15], e[2], c


if __name__ == "__main__":
    cases = list(product(range(1, 12), range(0, 13, 2), [0, 1, 3, 5]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter((z[1], z[2]) for z in out), out[:2])
    Path(".local/reserveextend").write_text(json.dumps(out))
