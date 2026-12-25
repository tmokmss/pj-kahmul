import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from lidmenu import insert, keyboard, rows, run, v

b = insert((9476, 2, 2, 1))[:19018] + v[19004:]


def wait(c):
    s, n, t, m = c
    w = b.copy()
    for i in range(6, 200):
        j = 2 * (9509 + i)
        w[j] &= 127
        w[j + 1] &= 127
        if (
            i in range(s, s + n, 2)
            or i in range(t, t + m, 2)
            or i >= 180
            and i % 2 == 0
        ):
            w[j] |= 128
            w[j + 1] |= 128
    assert keyboard(w) == w
    return w


def test(c):
    w = wait(c)
    p = next(rows(run(w[: 2 * 9768], False)))
    if p[7] == 18 or p[7] < 15:
        return
    q = next(rows(run(w[: 2 * 9981], False)))
    hp = [int(s.split(",")[3]) for s in q[-1].split("|") if s.startswith("342,")]
    left = sum(max(0, h - 899) for h in hp) if len(hp) == 8 else 999
    return left, q[16], p[9], p[7], q[7], c


if __name__ == "__main__":
    cases = list(
        product(range(6, 38, 4), range(8, 61, 8), range(94, 144, 4), [16, 40, 90])
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(r[2] for r in out), out[:3])
    Path(".local/lidbat").write_text(json.dumps(out))
