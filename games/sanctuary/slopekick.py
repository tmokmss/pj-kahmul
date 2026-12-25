import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from random import Random

from bypassproof import b
from run import rows, run


def kick(c):
    t, d, j, h, m = c
    v = bytearray(b[:5080])
    for i in range(t, 2540):
        k = (
            72
            if i == t + 1
            else 2 + 64 * (t + d <= i < t + d + j or h <= i < h + m or i > h + m)
        )
        v[2 * i] = v[2 * i] & 128 | k
    return v


def test(c):
    a = next(rows(run(kick(c), False)))
    if a[7] >= 40:
        return -a[3], a[4], a[5], a[8], c


if __name__ == "__main__":
    g = Random(659)
    cases = [
        (
            g.randint(2460, 2481),
            g.randint(4, 16),
            g.randint(4, 22),
            g.randint(2495, 2525),
            g.randint(1, 8),
        )
        for _ in range(3200)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:2], sum(-z[0] > 1998 * 512 for z in out))
    Path(".local/slopekick").write_text(json.dumps(out))
