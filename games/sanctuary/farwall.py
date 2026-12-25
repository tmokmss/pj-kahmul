import random
import re
from collections import Counter

from dualfuse import Path, ThreadPoolExecutor, a, encode, rows, run


def shot(c):
    t, i, j, k, f = c
    b = bytearray(a[: 2 * t] + encode(f"lf{i} ljf{j} l ljf{k} lf180"))
    b[2 * f + 1] = 2
    return b[: 2 * 3869]


def test(c):
    b = shot(c)
    r = next(rows(run(b, False)))
    bomb = re.search(r"\|322,1584,200,(\d+),", r[-1])
    if bomb and r[7]:
        return int(bomb[1]), r[3] // 512, r[4] // 512, r[11], r[12], r[14], r[2], c


if __name__ == "__main__":
    g = random.Random(284)
    cases = [
        (
            g.randint(3600, 3624),
            g.randint(1, 40),
            g.randint(1, 18),
            g.randint(20, 50),
            g.randint(3660, 3760),
        )
        for _ in range(1400)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    left = [
        z
        for z in out
        if 1872 < z[1] < 1920 and 175 <= z[2] <= 225 and z[3] == 10 and z[5] < 30
    ]
    print(len(out), len(left), Counter(z[0] for z in left), out[:1], left[:1])
    Path(".local/farwall").write_text(repr(out))
