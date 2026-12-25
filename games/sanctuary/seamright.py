import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from random import Random

from gateproof import best
from run import rows, run


def move(c):
    t, j, h, l, k, f = c
    return (
        best[:7166]
        + bytes([2, 0]) * (t - 3583)
        + bytes([66, 0]) * j
        + bytes([2, 0]) * h
        + bytes([66, 0]) * l
        + bytes([1, 0]) * k
        + bytes([65, 0]) * f
        + bytes([1, 0]) * (3810 - t - j - h - l - k - f)
    )


def test(c):
    a = next(rows(run(move(c), False)))
    if a[7] and a[4] > 112 * 512:
        return a[3], a[4], a[7], c


def wall_inputs():
    g = Random(117)
    return [
        (
            g.randint(3583, 3605),
            g.randint(1, 12),
            g.randint(1, 7),
            g.randint(24, 53),
            g.randint(1, 30),
            g.randint(1, 50),
        )
        for _ in range(2200)
    ]


if __name__ == "__main__":
    cases = wall_inputs()
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/seamright").write_text(json.dumps(out))
