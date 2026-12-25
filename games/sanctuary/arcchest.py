import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcfire import keyboard, w
from arcturn import turn
from run import encode, rows, run

base = turn((5212, 3, 5212, 5216))


def chest(c):
    a, b, h, j = c
    v = base[: 5576 * 2] + encode((f"ljo{a} " if a else "") + f"l{b} rjo{h}")
    for i in range(len(v) // 2, j):
        v += encode("lusb" if (j - i) % 2 == 0 else "lu")
    v += w[2 * 5605 :]
    assert keyboard(v) == v
    return v


def check(c):
    v = chest(c)
    p = next(rows(run(v[: 2 * (c[-1] + 88)], False)))
    if p[4] != 8192 or abs(p[3] - 263741) > 4500 or p[5] != 0:
        return
    q = next(rows(run(v[: 2 * (c[-1] + 370)], False)))
    return q[3], q[2], p[3], p[2], c, q[7]


if __name__ == "__main__":
    cases = list(product(range(5), range(1, 6), range(1, 8), range(5589, 5604)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(check, cases)))
    print(len(cases), len(out), out[:4])
    Path(".local/arcchest").write_text(json.dumps(out))
