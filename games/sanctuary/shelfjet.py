import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from random import Random

from run import encode, rows, run

base = encode(Path("sprinttrim.txt").read_text())


def fly(c):
    t, j, h, l, k, m = c
    b = bytearray(base[: 2 * 5360])
    for i in range(5235, 5360):
        jump = (
            j <= i < j + h or j + h < i < j + h + 1 + l or k <= i < k + m or i > k + m
        )
        b[2 * i] = (128 if i % 2 else 0) | int(i >= t) | (64 if jump else 0)
    return b


def test(c):
    r = next(rows(run(fly(c), False)))
    if r[7] >= 39 and r[3] < 722 * 512 and r[5] < -1400:
        return r[3], r[4], -r[7], r[8], c


if __name__ == "__main__":
    g = Random(868)
    cases = [
        (
            g.randint(5236, 5256),
            g.randint(5251, 5261),
            g.randint(1, 10),
            g.randint(38, 50),
            g.randint(5313, 5338),
            g.randint(1, 5),
        )
        for _ in range(4200)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:2], sum(z[0] <= 672 * 512 for z in out))
    Path(".local/shelfjet").write_text(json.dumps(out))
