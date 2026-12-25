import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from bypasslife import base
from run import encode, rows, run


def dive(c):
    t, h, g, d, l, k = c
    return (
        base[: 2 * 1095]
        + encode("rs") * (t - 1095)
        + encode("rjs") * h
        + encode("ls") * g
        + encode("djs") * d
        + encode("ls") * l
        + encode("rs") * k
        + encode("rjs50 rf60")
    )


def test(c):
    a = next(rows(run(dive(c)[: 2 * 1210], False)))
    if a[8] == 0 and a[3] > 224 * 512:
        return a[2], -a[3], a[4], c


if __name__ == "__main__":
    cases = [
        (t, h, g, d, l, 1135 - t - h - g - d - l)
        for t, h, g, d, l in product(
            range(1098, 1105), range(1, 8), range(1, 4), range(1, 7), range(2, 19, 2)
        )
        if t + h + g + d + l <= 1135
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3])
    Path(".local/bypassdive").write_text(json.dumps(out))
