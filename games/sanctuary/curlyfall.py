import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from detach import keyboard, off, on
from mesahoverfastcheck import fast
from run import rows, run


def burst(n):
    return (
        bytes([194, 192]) * n
        + bytes([226, 208])
        + off
        + bytes([2, 0])
        + bytes([34, 16])
        + on
    )


def fall(i, n):
    return fast[:3270] + bytes([130, 128]) * (i - 1635) + burst(n)


def probe(q):
    v = fall(*q) + bytes([2, 0]) * 55
    assert keyboard(v) == v
    r = next(rows(run(v, False)))
    return [q, r[:11]]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(probe, product(range(1644, 1654), range(1, 10))))
    print(len(out), sum(r[7] > 0 for _, r in out), out[:1])
    Path("curlyfall.json").write_text(json.dumps(out) + "\n")
